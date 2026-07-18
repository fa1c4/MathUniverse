import { defineConfig } from 'vite';

export default defineConfig({
  base: './',
  // Graph JSON and thousands of Markdown cards are synchronized by
  // tools/build_graph.py. Disabling Vite's public-directory copy avoids
  // recopying the full corpus during every front-end build.
  publicDir: false,
  build: {
    outDir: 'dist',
    emptyOutDir: false,
  },
});
