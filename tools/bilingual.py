"""Deterministic bilingual helpers used before optional LLM enrichment.

The goal is not to pretend that rule-based translation equals expert translation.
It produces useful draft Chinese labels from a mathematical glossary, records a
quality flag, and lets ``enrich_ollama.py`` replace drafts later.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from text_utils import normalize_space


ROOT = Path(__file__).resolve().parents[1]

# Long, high-value phrases first.  Exact names from the curated graph are added at
# runtime and therefore take precedence over this fallback glossary.
PHRASES: dict[str, str] = {
    "partial differential equations": "偏微分方程",
    "ordinary differential equations": "常微分方程",
    "differential equations": "微分方程",
    "algebraic geometry": "代数几何",
    "arithmetic geometry": "算术几何",
    "differential geometry": "微分几何",
    "euclidean geometry": "欧氏几何",
    "affine geometry": "仿射几何",
    "spherical geometry": "球面几何",
    "hyperbolic geometry": "双曲几何",
    "projective geometry": "射影几何",
    "lorentz geometry": "洛伦兹几何",
    "riemannian geometry": "黎曼几何",
    "algebraic topology": "代数拓扑",
    "differential topology": "微分拓扑",
    "number theory": "数论",
    "analytic number theory": "解析数论",
    "algebraic number theory": "代数数论",
    "computational number theory": "计算数论",
    "representation theory": "表示论",
    "group theory": "群论",
    "set theory": "集合论",
    "model theory": "模型论",
    "category theory": "范畴论",
    "operator algebras": "算子代数",
    "harmonic analysis": "调和分析",
    "functional analysis": "泛函分析",
    "complex analysis": "复分析",
    "numerical analysis": "数值分析",
    "mathematical analysis": "数学分析",
    "mathematical physics": "数学物理",
    "cosmology": "宇宙学",
    "theoretical computer science": "理论计算机科学",
    "computational complexity": "计算复杂性",
    "probability theory": "概率论",
    "stochastic processes": "随机过程",
    "high-dimensional geometry": "高维几何",
    "probabilistic combinatorics": "概率组合数学",
    "extremal combinatorics": "极值组合数学",
    "enumerative combinatorics": "枚举组合数学",
    "algebraic combinatorics": "代数组合数学",
    "linear algebra": "线性代数",
    "abstract algebra": "抽象代数",
    "commutative algebra": "交换代数",
    "homological algebra": "同调代数",
    "boolean algebra": "布尔代数",
    "lie groups": "李群",
    "lie algebras": "李代数",
    "galois groups": "伽罗瓦群",
    "permutation groups": "置换群",
    "abelian groups": "阿贝尔群",
    "finite groups": "有限群",
    "simple groups": "单群",
    "braid groups": "辫群",
    "fundamental group": "基本群",
    "homotopy groups": "同伦群",
    "homology and cohomology": "同调与上同调",
    "vector spaces": "向量空间",
    "function spaces": "函数空间",
    "hilbert spaces": "希尔伯特空间",
    "banach spaces": "巴拿赫空间",
    "metric spaces": "度量空间",
    "topological spaces": "拓扑空间",
    "moduli spaces": "模空间",
    "projective space": "射影空间",
    "universal covers": "万有覆盖",
    "vector bundles": "向量丛",
    "riemann surfaces": "黎曼曲面",
    "symplectic manifolds": "辛流形",
    "calabi-yau manifolds": "卡拉比–丘流形",
    "complex manifolds": "复流形",
    "differentiable manifolds": "微分流形",
    "smooth manifolds": "光滑流形",
    "elliptic curves": "椭圆曲线",
    "algebraic curves": "代数曲线",
    "algebraic varieties": "代数簇",
    "quadratic forms": "二次型",
    "modular forms": "模形式",
    "differential forms": "微分形式",
    "generating functions": "生成函数",
    "special functions": "特殊函数",
    "trigonometric functions": "三角函数",
    "holomorphic functions": "全纯函数",
    "exponential function": "指数函数",
    "logarithm function": "对数函数",
    "fourier transform": "傅里叶变换",
    "fast fourier transform": "快速傅里叶变换",
    "spherical harmonics": "球谐函数",
    "wave equation": "波动方程",
    "heat equation": "热方程",
    "schrödinger equation": "薛定谔方程",
    "navier–stokes equations": "纳维–斯托克斯方程",
    "navier-stokes equations": "纳维–斯托克斯方程",
    "einstein equations": "爱因斯坦方程",
    "euler–lagrange equations": "欧拉–拉格朗日方程",
    "euler-lagrange equations": "欧拉–拉格朗日方程",
    "diophantine equations": "丢番图方程",
    "polynomial equations": "多项式方程",
    "linear equations": "线性方程",
    "difference equations": "差分方程",
    "integral equations": "积分方程",
    "central limit theorem": "中心极限定理",
    "prime number theorem": "素数定理",
    "fundamental theorem": "基本定理",
    "fixed point theorem": "不动点定理",
    "index theorem": "指标定理",
    "riemann hypothesis": "黎曼猜想",
    "continuum hypothesis": "连续统假设",
    "poincaré conjecture": "庞加莱猜想",
    "poincare conjecture": "庞加莱猜想",
    "calabi conjecture": "卡拉比猜想",
    "abc conjecture": "ABC 猜想",
    "birch–swinnerton-dyer conjecture": "伯奇–斯温纳顿-戴尔猜想",
    "birch-swinnerton-dyer conjecture": "伯奇–斯温纳顿-戴尔猜想",
    "p versus np": "P 与 NP",
    "local and global": "局部与整体",
    "existence and uniqueness": "存在性与唯一性",
    "necessary and sufficient conditions": "充要条件",
    "eigenvalues and eigenvectors": "特征值与特征向量",
    "homomorphisms, isomorphisms, and automorphisms": "同态、同构与自同构",
    "rings, ideals, and modules": "环、理想与模",
    "quaternions, octonions, and normed division algebras": "四元数、八元数与赋范除代数",
    "random variables": "随机变量",
    "probability distributions": "概率分布",
    "phase transitions": "相变",
    "critical phenomena": "临界现象",
    "brownian motion": "布朗运动",
    "random walks": "随机游走",
    "markov chains": "马尔可夫链",
    "quantum computation": "量子计算",
    "quantum groups": "量子群",
    "mirror symmetry": "镜像对称",
    "general relativity": "广义相对论",
    "special relativity": "狭义相对论",
    "string theory": "弦理论",
    "statistical mechanics": "统计力学",
    "information theory": "信息论",
    "coding theory": "编码理论",
    "cryptography": "密码学",
    "optimization": "优化",
    "linear programming": "线性规划",
    "simplex algorithm": "单纯形算法",
    "euclidean algorithm": "欧几里得算法",
    "newton-raphson method": "牛顿–拉夫森法",
    "newton’s method": "牛顿法",
    "newton's method": "牛顿法",
    "monte carlo method": "蒙特卡洛方法",
    "variational methods": "变分方法",
    "calculus of variations": "变分法",
    "lagrange multipliers": "拉格朗日乘子",
    "numerical methods": "数值方法",
    "finite element method": "有限元法",
    "finite difference method": "有限差分法",
    "spectral methods": "谱方法",
    "error analysis": "误差分析",
    "condition numbers": "条件数",
    "well-posedness": "适定性",
    "stability": "稳定性",
    "compactness": "紧致性",
    "connectedness": "连通性",
    "completeness": "完备性",
    "continuity": "连续性",
    "differentiation": "微分",
    "integration": "积分",
    "convergence": "收敛",
    "divergence": "发散",
    "duality": "对偶性",
    "symmetry": "对称性",
    "curvature": "曲率",
    "dimension": "维数",
    "spectrum": "谱",
    "determinants": "行列式",
    "matrices": "矩阵",
    "linear maps": "线性映射",
    "linear operators": "线性算子",
    "tensor products": "张量积",
    "equivalence relations": "等价关系",
    "binary operations": "二元运算",
    "natural numbers": "自然数",
    "rational numbers": "有理数",
    "real numbers": "实数",
    "complex numbers": "复数",
    "prime numbers": "素数",
    "number fields": "数域",
    "continued fractions": "连分数",
    "modular arithmetic": "模算术",
    "irrational numbers": "无理数",
    "transcendental numbers": "超越数",
    "cardinal numbers": "基数",
    "ordinal numbers": "序数",
    "axiom of choice": "选择公理",
    "axiom of determinacy": "决定性公理",
    "peano axioms": "皮亚诺公理",
    "zermelo–fraenkel axioms": "策梅洛–弗兰克尔公理",
    "zermelo-fraenkel axioms": "策梅洛–弗兰克尔公理",
    "proof theory": "证明论",
    "computability": "可计算性",
    "decidability": "可判定性",
    "undecidability": "不可判定性",
    "formal systems": "形式系统",
    "mathematical logic": "数理逻辑",
    "graph theory": "图论",
    "graph algorithms": "图算法",
    "expander graphs": "扩展图",
    "ramsey theory": "拉姆齐理论",
    "matroids": "拟阵",
    "designs": "组合设计",
    "partitions": "分拆",
    "generatingfunctionology": "生成函数方法",
    "pseudorandomness": "伪随机性",
    "np-completeness": "NP 完全性",
    "circuit complexity": "电路复杂性",
    "proof complexity": "证明复杂性",
    "randomized algorithms": "随机算法",
    "approximation algorithms": "近似算法",
    "online algorithms": "在线算法",
    "dynamic programming": "动态规划",
    "divide and conquer": "分治法",
    "convex geometry": "凸几何",
    "convex bodies": "凸体",
    "sphere packing": "球堆积",
    "lattice packing": "格堆积",
    "the leech lattice": "利奇格",
    "the monster group": "魔群",
    "knot polynomials": "纽结多项式",
    "ricci flow": "里奇流",
    "ising model": "伊辛模型",
    "mandelbrot set": "曼德博集合",
    "teichmüller theory": "泰希米勒理论",
    "teichmuller theory": "泰希米勒理论",
}

WORDS: dict[str, str] = {
    "introduction": "引言",
    "background": "背景",
    "preliminaries": "预备知识",
    "preliminary": "预备",
    "definition": "定义",
    "definitions": "定义",
    "basic": "基本",
    "main": "主要",
    "general": "一般",
    "modern": "现代",
    "classical": "经典",
    "historical": "历史",
    "history": "历史",
    "development": "发展",
    "origin": "起源",
    "origins": "起源",
    "example": "例子",
    "examples": "例子",
    "application": "应用",
    "applications": "应用",
    "method": "方法",
    "methods": "方法",
    "algorithm": "算法",
    "algorithms": "算法",
    "problem": "问题",
    "problems": "问题",
    "question": "问题",
    "questions": "问题",
    "theorem": "定理",
    "theorems": "定理",
    "conjecture": "猜想",
    "conjectures": "猜想",
    "proof": "证明",
    "proofs": "证明",
    "conclusion": "总结",
    "conclusions": "总结",
    "remarks": "补充说明",
    "remark": "说明",
    "discussion": "讨论",
    "overview": "概览",
    "epilogue": "尾声",
    "motivation": "动机",
    "construction": "构造",
    "constructions": "构造",
    "classification": "分类",
    "enumeration": "枚举",
    "counting": "计数",
    "estimates": "估计",
    "averages": "平均",
    "properties": "性质",
    "property": "性质",
    "structure": "结构",
    "structures": "结构",
    "systems": "系统",
    "system": "系统",
    "models": "模型",
    "model": "模型",
    "spaces": "空间",
    "space": "空间",
    "groups": "群",
    "group": "群",
    "rings": "环",
    "ring": "环",
    "fields": "域",
    "field": "域",
    "modules": "模",
    "module": "模",
    "functions": "函数",
    "function": "函数",
    "operators": "算子",
    "operator": "算子",
    "equations": "方程",
    "equation": "方程",
    "numbers": "数",
    "number": "数",
    "integers": "整数",
    "primes": "素数",
    "polynomials": "多项式",
    "polynomial": "多项式",
    "curves": "曲线",
    "curve": "曲线",
    "manifolds": "流形",
    "manifold": "流形",
    "sets": "集合",
    "set": "集合",
    "points": "点",
    "point": "点",
    "lines": "直线",
    "line": "直线",
    "maps": "映射",
    "map": "映射",
    "theory": "理论",
    "theories": "理论",
    "geometry": "几何",
    "algebra": "代数",
    "analysis": "分析",
    "topology": "拓扑",
    "logic": "逻辑",
    "combinatorics": "组合数学",
    "probability": "概率",
    "statistics": "统计",
    "physics": "物理",
    "mathematics": "数学",
    "mathematical": "数学",
    "computation": "计算",
    "complexity": "复杂性",
    "random": "随机",
    "linear": "线性",
    "nonlinear": "非线性",
    "algebraic": "代数",
    "analytic": "解析",
    "geometric": "几何",
    "probabilistic": "概率",
    "numerical": "数值",
    "finite": "有限",
    "infinite": "无限",
    "local": "局部",
    "global": "整体",
    "higher": "高阶",
    "dimensions": "维数",
    "variables": "变量",
    "variable": "变量",
    "relations": "关系",
    "relation": "关系",
    "operations": "运算",
    "operation": "运算",
    "transformations": "变换",
    "transformation": "变换",
    "symmetries": "对称性",
    "invariants": "不变量",
    "existence": "存在性",
    "uniqueness": "唯一性",
    "factorization": "因子分解",
    "decomposition": "分解",
    "refinement": "细化",
    "recursion": "递归",
    "iteration": "迭代",
    "optimization": "优化",
    "stability": "稳定性",
    "universality": "普适性",
    "forcing": "力迫",
    "determinacy": "决定性",
    "compactness": "紧致性",
    "cryptography": "密码学",
    "information": "信息",
    "insurance": "保险",
    "replication": "复制",
    "genomics": "基因组学",
    "physiology": "生理学",
    "spectroscopy": "光谱学",
    "fullerenes": "富勒烯",
    "constructivism": "构成主义",
    "self-duality": "自对偶性",
    "projections": "投影",
    "ideals": "理想",
    "tableaux": "杨表",
    "percolation": "渗流",
    "factors": "因子",
    "tori": "环面",
    "orbifolds": "轨形",
    "schemes": "概形",
    "goals": "目标",
    "search": "搜索",
    "process": "过程",
    "topics": "主题",
    "tools": "工具",
}


# Additional vocabulary for subsection headings.  These entries intentionally
# favor clear, compact mathematical labels over literal sentence translation.
WORDS.update({
    "what": "什么", "why": "为什么", "how": "如何", "is": "是", "are": "是",
    "was": "曾经", "does": "会", "do": "做", "can": "能够", "have": "具有",
    "has": "具有", "all": "所有", "some": "若干", "other": "其他", "others": "其他",
    "new": "新", "old": "旧", "more": "更多", "most": "多数", "many": "许多",
    "several": "多个", "one": "一", "two": "二", "three": "三", "four": "四",
    "good": "良好", "large": "大", "small": "小", "standard": "标准",
    "important": "重要", "different": "不同", "same": "相同", "special": "特殊",
    "further": "进一步", "brief": "简述", "initial": "初始", "final": "最终",
    "early": "早期", "contemporary": "当代", "future": "未来", "critical": "临界",
    "exact": "精确", "explicit": "显式", "abstract": "抽象", "formal": "形式化",
    "rigorous": "严格", "illegal": "非严格", "conditional": "条件性",
    "compatible": "相容", "unique": "唯一", "finitely": "有限生成地",
    "continuous": "连续", "discrete": "离散", "composite": "复合",
    "efficient": "高效", "nongeometric": "非几何", "philosophical": "哲学",
    "social": "社会", "chemical": "化学", "public-key": "公钥",
    "elementary": "初等", "logical": "逻辑", "free": "自由", "bound": "约束",
    "fully": "完全", "equal": "相等", "false": "错误", "imaginary": "虚",
    "naive": "朴素", "western": "西方", "islamic": "伊斯兰", "arab": "阿拉伯",
    "greek": "希腊", "latin": "拉丁", "medieval": "中世纪",
    "eighteenth-century": "十八世纪", "nineteenth-century": "十九世纪",
    "twentieth-century": "二十世纪", "century": "世纪", "world": "世界",
    "universe": "宇宙", "people": "人物", "school": "学派", "era": "时代",
    "west": "西方", "babylon": "巴比伦", "hellenistic": "希腊化",
    "revival": "复兴", "acceptance": "接受", "aftermath": "后续影响",
    "commentators": "注释家", "abacists": "算盘派", "algorists": "算法派",
    "branches": "分支", "concepts": "概念", "connectives": "联结词",
    "quantifiers": "量词", "negation": "否定", "formality": "形式化程度",
    "substructures": "子结构", "products": "积", "quotients": "商",
    "limits": "极限", "metrics": "度量", "riemannian": "黎曼",
    "solving": "求解", "classifying": "分类", "generalizing": "推广",
    "generalization": "推广", "reformulation": "重新表述", "revisited": "再论",
    "identifying": "识别", "building": "构造", "blocks": "基本块",
    "families": "族", "nonequivalence": "非等价性", "equivalence": "等价性",
    "weakening": "弱化", "hypotheses": "假设", "strengthening": "强化",
    "conclusions": "结论", "proving": "证明", "result": "结果",
    "discovering": "发现", "patterns": "模式", "explaining": "解释",
    "apparent": "表面", "coincidences": "巧合", "measuring": "测量",
    "determining": "判定", "whether": "是否", "working": "处理",
    "arguments": "论证", "evidence": "证据", "finding": "寻找",
    "giving": "给出", "looking": "展望", "ahead": "未来", "focus": "重点",
    "interest": "兴趣", "quest": "探索", "understand": "理解",
    "calculate": "计算", "calculation": "计算", "calculations": "计算",
    "approximation": "近似", "approximations": "近似", "recurrence": "递推",
    "recursive": "递归", "formalization": "形式化", "formulation": "表述",
    "shift": "移位", "roots": "根", "root": "根", "behavior": "行为",
    "finiteness": "有限性", "formulas": "公式", "formula": "公式",
    "aspects": "方面", "choices": "选择", "program": "纲领",
    "principle": "原理", "laws": "定律", "value": "值", "values": "值",
    "size": "大小", "gaps": "间隙", "bounds": "界", "deviation": "偏差",
    "mean": "均值", "normal": "正态", "distribution": "分布",
    "scaling": "标度", "energy": "能量", "control": "控制",
    "efficiency": "效率", "errors": "误差", "solution": "解", "solutions": "解",
    "study": "研究", "presented": "表述", "discussed": "讨论",
    "fundamental": "基本", "generated": "生成", "word": "词语",
    "themes": "主题", "ideas": "思想", "truth": "真理", "image": "像",
    "influences": "影响", "perspective": "视角", "approach": "方法",
    "philosophy": "哲学", "communication": "通信", "computer": "计算机",
    "encryption": "加密", "encoding": "编码", "decoding": "解码",
    "pricing": "定价", "design": "设计", "database": "数据库",
    "spectroscopy": "光谱学", "fullerenes": "富勒烯", "genomics": "基因组学",
    "physiology": "生理学", "insurance": "保险", "replication": "复制",
    "representations": "表示", "representation": "表示", "arithmetic": "算术",
    "elliptic": "椭圆", "quadratic": "二次", "hermitian": "厄米",
    "projective": "射影", "symplectic": "辛", "modular": "模",
    "teichmüller": "泰希米勒", "teichmuller": "泰希米勒",
    "lattices": "格", "lattice": "格", "expanders": "扩展图",
    "knots": "纽结", "singularities": "奇点", "surfaces": "曲面",
    "varieties": "簇", "intersection": "交", "cohomology": "上同调",
    "wavelets": "小波", "ciphers": "密码", "cipher": "密码",
    "codes": "码", "code": "码", "dynamics": "动力系统",
    "phase": "相", "transition": "转变", "exponents": "指数",
    "quantum": "量子", "black": "黑", "hole": "洞", "holes": "洞",
    "minkowski": "闵可夫斯基", "fredholm": "弗雷德霍姆",
    "weierstrass": "魏尔斯特拉斯", "hilbert’s": "希尔伯特的",
    "brouwer’s": "布劳威尔的", "euclid’s": "欧几里得的",
    "church’s": "丘奇的", "sloane’s": "斯隆的", "riemann": "黎曼",
    "weil": "韦伊", "homfly": "HOMFLY", "voas": "顶点算子代数",
    "moduli": "模空间", "package": "程序包", "circle": "圆", "square": "平方",
    "binary": "二元", "integer": "整数", "graph": "图", "cardinals": "基数",
    "axioms": "公理", "paradox": "悖论", "music": "音乐", "numeracy": "数感",
    "using": "使用", "developments": "发展", "dynamical": "动力",
    "combinatorial": "组合", "computational": "计算", "complex": "复",
    "not": "非", "than": "比", "about": "关于", "around": "围绕",
    "at": "在", "as": "作为", "there": "存在", "that": "该", "out": "之外",
    "ones": "对象", "between": "之间", "need": "需要", "mean": "含义",
    "p": "P", "np": "NP", "l": "L", "m": "M", "n": "N", "d": "D",
    "g": "G", "b": "B", "k": "K", "s": "S",
})

STOPWORDS = {"the", "a", "an", "of", "in", "on", "for", "to", "with", "by", "its", "their"}
CONNECTORS = {"and": "与", "or": "或", "versus": "与", "vs": "与", "from": "从", "between": "之间", "after": "之后", "before": "之前", "through": "通过"}


def normalize_key(value: str) -> str:
    value = normalize_space(value).strip(' "“”‘’')
    value = value.replace("–", "-").replace("—", "-")
    return value.casefold()


def load_exact_map(seed_path: Path | None = None, extra_path: Path | None = None) -> dict[str, str]:
    """Load curated and user-supplied English-to-Chinese title mappings.

    Later files override earlier ones. ``title_translations.user.json`` is kept
    separate so a local Ollama run can enrich headings without modifying the
    reproducible built-in glossary.
    """

    result: dict[str, str] = {}
    seed_path = seed_path or ROOT / "data" / "seedGraph.json"
    extra_path = extra_path or ROOT / "config" / "extra_articles.json"

    # Article-specific names first, then the curated seed graph.
    if extra_path.is_file():
        payload = json.loads(extra_path.read_text(encoding="utf-8"))
        for item in payload.values():
            en = item.get("title_en")
            cn = item.get("title_cn")
            if en and cn:
                result[normalize_key(str(en))] = str(cn)
    if seed_path.is_file():
        payload = json.loads(seed_path.read_text(encoding="utf-8"))
        for node in payload.get("nodes", []):
            en = node.get("nameEn")
            cn = node.get("name")
            if en and cn:
                result[normalize_key(str(en))] = str(cn)

    # Built-in exact corrections and local user enrichment override both.
    for mapping_path in (
        ROOT / "config" / "title_translations.json",
        ROOT / "config" / "title_translations.user.json",
    ):
        if not mapping_path.is_file():
            continue
        payload = json.loads(mapping_path.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            continue
        for english, chinese in payload.items():
            if english and chinese:
                result[normalize_key(str(english))] = str(chinese)
    return result


def _replace_phrases(text: str) -> tuple[str, bool]:
    result = text
    changed = False
    for english in sorted(PHRASES, key=len, reverse=True):
        pattern = re.compile(r"(?<![A-Za-z])" + re.escape(english) + r"(?![A-Za-z])", re.IGNORECASE)
        result, count = pattern.subn(PHRASES[english], result)
        if count:
            changed = True
    return result, changed


def translate_title(title: str, exact_map: dict[str, str] | None = None) -> tuple[str, str]:
    """Return ``(draft_chinese_title, quality)``.

    Quality is ``curated`` for an exact curated match, ``glossary`` when all lexical
    content was translated, and ``mixed-draft`` when named or uncommon English terms
    remain.  The latter is intentionally visible to the optional enrichment step.
    """

    if exact_map is None:
        exact_map = load_exact_map()
    original = normalize_space(title).strip()
    key = normalize_key(original)
    if key in exact_map:
        return exact_map[key], "curated"

    # High-value sentence templates.
    match = re.fullmatch(r"What Is (.+)\?", original, re.IGNORECASE)
    if match:
        inner, quality = translate_title(match.group(1), {})
        return f"什么是{inner}？", quality
    match = re.fullmatch(r"Why (.+)\?", original, re.IGNORECASE)
    if match:
        inner, quality = translate_title(match.group(1), {})
        return f"为什么要研究{inner}？", quality
    match = re.fullmatch(r"(.+?) versus (.+)", original, re.IGNORECASE)
    if match:
        left, q1 = translate_title(match.group(1), {})
        right, q2 = translate_title(match.group(2), {})
        return f"{left}与{right}的比较", "mixed-draft" if "draft" in q1 + q2 else "glossary"
    match = re.fullmatch(r"From (.+?) to (.+)", original, re.IGNORECASE)
    if match:
        left, q1 = translate_title(match.group(1), {})
        right, q2 = translate_title(match.group(2), {})
        return f"从{left}到{right}", "mixed-draft" if "draft" in q1 + q2 else "glossary"
    match = re.fullmatch(r"(?:The )?Number of (.+)", original, re.IGNORECASE)
    if match:
        inner, quality = translate_title(match.group(1), {})
        return f"{inner}的数量", quality
    match = re.fullmatch(r"(One|Two|Three|Four|Five|Six|Seven|Eight|Nine|Ten) (.+)", original, re.IGNORECASE)
    if match:
        numerals = {"one": "一", "two": "两", "three": "三", "four": "四", "five": "五", "six": "六", "seven": "七", "eight": "八", "nine": "九", "ten": "十"}
        inner, quality = translate_title(match.group(2), {})
        return f"{numerals[match.group(1).casefold()]}个{inner}", quality
    match = re.fullmatch(r"(.+?) between (.+)", original, re.IGNORECASE)
    if match:
        left, q1 = translate_title(match.group(1), {})
        right, q2 = translate_title(match.group(2), {})
        return f"{right}之间的{left}", "mixed-draft" if "draft" in q1 + q2 else "glossary"
    match = re.fullmatch(r"(.+?) of (.+)", original, re.IGNORECASE)
    if match:
        left, q1 = translate_title(match.group(1), {})
        right, q2 = translate_title(match.group(2), {})
        return f"{right}的{left}", "mixed-draft" if "draft" in q1 + q2 else "glossary"
    match = re.fullmatch(r"(.+?) in (.+)", original, re.IGNORECASE)
    if match:
        left, q1 = translate_title(match.group(1), {})
        right, q2 = translate_title(match.group(2), {})
        return f"{right}中的{left}", "mixed-draft" if "draft" in q1 + q2 else "glossary"
    match = re.fullmatch(r"(.+?) on (.+)", original, re.IGNORECASE)
    if match:
        left, q1 = translate_title(match.group(1), {})
        right, q2 = translate_title(match.group(2), {})
        return f"{right}上的{left}", "mixed-draft" if "draft" in q1 + q2 else "glossary"
    match = re.fullmatch(r"(.+?) for (.+)", original, re.IGNORECASE)
    if match:
        left, q1 = translate_title(match.group(1), {})
        right, q2 = translate_title(match.group(2), {})
        return f"{right}的{left}", "mixed-draft" if "draft" in q1 + q2 else "glossary"
    match = re.fullmatch(r"Applications? of (.+)", original, re.IGNORECASE)
    if match:
        inner, quality = translate_title(match.group(1), {})
        return f"{inner}的应用", quality
    match = re.fullmatch(r"Examples? of (.+)", original, re.IGNORECASE)
    if match:
        inner, quality = translate_title(match.group(1), {})
        return f"{inner}的例子", quality
    match = re.fullmatch(r"The Development of (.+)", original, re.IGNORECASE)
    if match:
        inner, quality = translate_title(match.group(1), {})
        return f"{inner}的发展", quality
    match = re.fullmatch(r"The Mathematics of (.+)", original, re.IGNORECASE)
    if match:
        inner, quality = translate_title(match.group(1), {})
        return f"{inner}中的数学", quality

    replaced, _ = _replace_phrases(original)
    tokens = re.findall(r"[A-Za-z]+(?:[-’'][A-Za-z]+)*|\d+(?:\.\d+)*|[^A-Za-z\d\s]+|\s+", replaced)
    out: list[str] = []
    unknown = False
    for token in tokens:
        if token.isspace():
            out.append(" ")
            continue
        if re.fullmatch(r"[A-Za-z]+(?:[-’'][A-Za-z]+)*", token):
            lower = token.casefold()
            if lower in STOPWORDS:
                # Chinese word order is handled only approximately; dropping articles
                # and many prepositions produces cleaner mathematical labels.
                continue
            if lower in CONNECTORS:
                out.append(CONNECTORS[lower])
            elif lower in WORDS:
                out.append(WORDS[lower])
            else:
                out.append(token)
                unknown = True
        else:
            out.append(token)

    value = "".join(out)
    value = re.sub(r"\s+", " ", value).strip()
    value = value.replace(" ,", "，").replace(",", "，").replace(" :", "：").replace(":", "：")
    value = value.replace(" ;", "；").replace(";", "；")
    value = re.sub(r"\s*与\s*", "与", value)
    value = re.sub(r"\s*从\s*", "从", value)
    value = re.sub(r"\s+的\s+", "的", value)
    # Remove spaces introduced between adjacent Chinese words and punctuation,
    # while retaining readable spacing around Latin acronyms and names.
    value = re.sub(r"(?<=[\u4e00-\u9fff])\s+(?=[\u4e00-\u9fff])", "", value)
    value = re.sub(r"\s*([，：；？！])\s*", r"\1", value)
    value = re.sub(r"，与", "与", value)
    value = value.strip(" -") or original
    if re.search(r"[A-Za-z]{3,}", value):
        unknown = True
    return value, "mixed-draft" if unknown else "glossary"


def section_summary_cn(title_cn: str, title_en: str, article_cn: str, branch_cn: str, quality: str) -> str:
    if quality == "mixed-draft" and title_cn != title_en:
        label = f"“{title_cn}”（{title_en}）"
    else:
        label = f"“{title_cn}”"
    return (
        f"本节围绕{label}展开，提炼其核心定义、主要论证、典型问题与例子，"
        f"并说明它在“{article_cn}”以及{branch_cn}知识体系中的位置。"
    )
