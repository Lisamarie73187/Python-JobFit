import { fileURLToPath, URL } from 'node:url'
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    // JobFit's own port. The API only allows this origin (CORS_ORIGINS in app/config.py), and
    // strictPort stops with an error instead of silently moving to another port.
    port: 5180,
    strictPort: true,
  },
  resolve: {
    // `@/` means `src/`, so deep files don't need ../../../ imports. Matches tsconfig.app.json.
    alias: { '@': fileURLToPath(new URL('./src', import.meta.url)) },
  },
})
