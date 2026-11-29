import { readdirSync } from 'node:fs';
import { defineConfig } from 'vite';

// Every page is its own entry: home, the AI Workforce page and one page per built-in capability.
const capabilityPages = Object.fromEntries(
  readdirSync('ai-workforce')
    .filter((f) => f.endsWith('.html'))
    .map((f) => [`cap-${f.replace('.html', '')}`, `ai-workforce/${f}`]),
);

export default defineConfig({
  server: { port: 5173, strictPort: true },
  build: {
    rollupOptions: {
      input: { main: 'index.html', workforce: 'ai-workforce.html', profile: 'profile.html', pricing: 'pricing.html', integrations: 'integrations.html', security: 'security.html', ...capabilityPages },
    },
  },
});
