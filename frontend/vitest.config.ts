import { defineConfig } from "vitest/config";
import react from "@vitejs/plugin-react";
import path from "node:path";

const projectRoot = __dirname;

export default defineConfig({
  plugins: [react()],
  resolve: {
    alias: {
      "@": path.resolve(projectRoot),
      react: path.resolve(projectRoot, "node_modules/react"),
      "react-dom": path.resolve(projectRoot, "node_modules/react-dom"),
      "@testing-library/react": path.resolve(projectRoot, "node_modules/@testing-library/react"),
      "@testing-library/user-event": path.resolve(projectRoot, "node_modules/@testing-library/user-event"),
    },
  },
  server: {
    fs: {
      allow: [path.resolve(projectRoot, "..")],
    },
  },
  test: {
    environment: "jsdom",
    setupFiles: [path.resolve(projectRoot, "setupTests.ts")],
    include: [
      path.resolve(projectRoot, "../tests/frontend/component/**/*.test.ts?(x)"),
      path.resolve(projectRoot, "../tests/frontend/e2e/**/*.test.ts?(x)"),
    ],
  },
});
