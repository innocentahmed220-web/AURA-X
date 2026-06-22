import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// The Electron renderer is loaded from disk (file://) in production, so use a
// relative base. In dev, Vite serves on port 5173 (see electron/main.ts).
export default defineConfig({
  base: "./",
  plugins: [react()],
  server: {
    port: 5173,
    strictPort: true,
  },
  build: {
    outDir: "dist",
    emptyOutDir: true,
  },
});
