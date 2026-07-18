#!/usr/bin/env python3
"""Launch the prebuilt MathUniverse static site with a selected language.

Examples on Windows 11:
    python start.py --cn
    python start.py --en
    python start.py --en --port 8765
"""

from __future__ import annotations

import argparse
import contextlib
import http.server
import json
import socket
import socketserver
import sys
import threading
import time
import urllib.parse
import webbrowser
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent
DIST_DIR = PROJECT_DIR / "dist"
DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 8000
VERSION_FILE = PROJECT_DIR / "VERSION"


def load_versions() -> dict[str, str]:
    """Read simple ``key=value`` release metadata without extra packages."""
    versions: dict[str, str] = {}
    if not VERSION_FILE.is_file():
        return versions
    for raw_line in VERSION_FILE.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        versions[key.strip()] = value.strip()
    return versions


VERSIONS = load_versions()


MESSAGES = {
    "cn": {
        "description": "启动 MathUniverse 3D 数学知识图谱",
        "port_busy": "端口 {preferred} 已被占用，改用 {candidate}。",
        "no_ports": "从 {preferred} 开始的 101 个端口均不可用。",
        "browser_error": "未能自动打开浏览器：{error}",
        "missing_dist": "找不到构建产物 dist/index.html。",
        "build_hint": "请先执行 npm install 与 npm run build，或重新解压完整发行包。",
        "started": "MathUniverse · 3D 数学知识图谱已启动",
        "language": "语言：中文",
        "address": "地址：{url}",
        "stop_hint": "按 Ctrl+C 停止服务。",
        "stopped": "服务已停止。",
        "failed": "启动失败：{error}",
    },
    "en": {
        "description": "Launch the MathUniverse 3D mathematics knowledge graph",
        "port_busy": "Port {preferred} is busy; using {candidate} instead.",
        "no_ports": "No available port was found in the 101-port range starting at {preferred}.",
        "browser_error": "Could not open the browser automatically: {error}",
        "missing_dist": "The prebuilt file dist/index.html was not found.",
        "build_hint": "Run npm install and npm run build, or extract the complete release archive again.",
        "started": "MathUniverse · 3D Mathematics Knowledge Graph is running",
        "language": "Language: English",
        "address": "Address: {url}",
        "stop_hint": "Press Ctrl+C to stop the server.",
        "stopped": "Server stopped.",
        "failed": "Failed to start: {error}",
    },
}


class MathUniverseHandler(http.server.SimpleHTTPRequestHandler):
    """Serve ``dist`` and expose the language selected by ``start.py``."""

    runtime_language = "cn"
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".md": "text/markdown; charset=utf-8",
        ".json": "application/json; charset=utf-8",
    }

    def __init__(self, *args: object, **kwargs: object) -> None:
        super().__init__(*args, directory=str(DIST_DIR), **kwargs)

    def do_GET(self) -> None:  # noqa: N802 - inherited HTTP method name
        request_path = urllib.parse.urlsplit(self.path).path
        if request_path == "/runtime-config.json":
            payload = json.dumps(
                {
                    "language": self.runtime_language,
                    "availableLanguages": ["cn", "en"],
                    "project": "MathUniverse",
                    "appVersion": VERSIONS.get("app_version", "development"),
                    "schemaVersion": VERSIONS.get("schema_version", "unknown"),
                    "corpusVersion": VERSIONS.get("corpus_version", "unknown"),
                },
                ensure_ascii=False,
            ).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(payload)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(payload)
            return
        super().do_GET()

    def end_headers(self) -> None:
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()

    def log_message(self, fmt: str, *args: object) -> None:
        sys.stdout.write("[MathUniverse] " + (fmt % args) + "\n")


class ReusableThreadingHTTPServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def port_is_available(host: str, port: int) -> bool:
    with contextlib.closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as sock:
        try:
            sock.bind((host, port))
        except OSError:
            return False
    return True


def choose_port(host: str, preferred: int, language: str) -> int:
    messages = MESSAGES[language]
    if preferred == 0:
        with contextlib.closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as sock:
            sock.bind((host, 0))
            return int(sock.getsockname()[1])

    if port_is_available(host, preferred):
        return preferred

    for candidate in range(preferred + 1, preferred + 101):
        if port_is_available(host, candidate):
            print(messages["port_busy"].format(preferred=preferred, candidate=candidate))
            return candidate

    raise RuntimeError(messages["no_ports"].format(preferred=preferred))


def open_browser_later(url: str, language: str) -> None:
    messages = MESSAGES[language]

    def worker() -> None:
        time.sleep(0.6)
        try:
            webbrowser.open(url, new=2)
        except Exception as exc:  # pragma: no cover - OS/browser dependent
            print(messages["browser_error"].format(error=exc))

    threading.Thread(target=worker, daemon=True).start()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Launch MathUniverse / 启动 MathUniverse")
    language = parser.add_mutually_exclusive_group()
    language.add_argument("--en", action="store_true", help="start the English interface")
    language.add_argument("--cn", action="store_true", help="启动中文界面（默认）")
    parser.add_argument("--host", default=DEFAULT_HOST, help=f"listen address / 监听地址，默认 {DEFAULT_HOST}")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="port; use 0 for an automatic port / 端口；0 表示自动选择")
    parser.add_argument("--no-browser", action="store_true", help="do not open a browser automatically / 不自动打开浏览器")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    language = "en" if args.en else "cn"
    messages = MESSAGES[language]

    if not DIST_DIR.is_dir() or not (DIST_DIR / "index.html").is_file():
        print(messages["missing_dist"])
        print(messages["build_hint"])
        return 1

    try:
        port = choose_port(args.host, args.port, language)
    except RuntimeError as exc:
        print(exc)
        return 1

    MathUniverseHandler.runtime_language = language
    display_host = "localhost" if args.host in {"0.0.0.0", "127.0.0.1"} else args.host
    url = f"http://{display_host}:{port}/?lang={language}"

    try:
        with ReusableThreadingHTTPServer((args.host, port), MathUniverseHandler) as server:
            print(f"\n{messages['started']}")
            print(messages["language"])
            print(messages["address"].format(url=url))
            print(messages["stop_hint"] + "\n")
            if not args.no_browser:
                open_browser_later(url, language)
            server.serve_forever()
    except KeyboardInterrupt:
        print("\n" + messages["stopped"])
    except OSError as exc:
        print(messages["failed"].format(error=exc))
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
