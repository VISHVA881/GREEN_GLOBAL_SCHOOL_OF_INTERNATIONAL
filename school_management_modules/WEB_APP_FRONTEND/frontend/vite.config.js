import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Requests to /api go to the API gateway, so the browser has no CORS problem
const gateway = {
  "/api": {
    target: "http://127.0.0.1:8000",
    changeOrigin: true,
    rewrite: (path) => path.replace(/^\/api/, ""),
  },
};

export default defineConfig({
  plugins: [react()],
  server: { port: 5173, proxy: gateway },
  preview: { proxy: gateway },
});
