import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// The live site uses clean addresses (/timeline, /laws/ca-sb53), so assets load from
// the site root. A build with VITE_ROUTER=hash (used for the Claude artifact preview)
// keeps relative asset paths and #name addresses instead.
const hash = process.env.VITE_ROUTER === 'hash';

export default defineConfig({
  base: hash ? './' : '/',
  plugins: [react()],
  build: { outDir: 'dist', assetsDir: 'assets', sourcemap: false }
});
