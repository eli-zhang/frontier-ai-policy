import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// Relative asset paths so the built site works from any folder.
export default defineConfig({
  base: './',
  plugins: [react()],
  build: { outDir: 'dist', assetsDir: 'assets', sourcemap: false }
});
