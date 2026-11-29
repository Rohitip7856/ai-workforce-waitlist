import { readdirSync } from 'node:fs';
import { defineConfig } from 'vite';

// Every page is its own entry: home, the AI Employees page and one page per built-in capability.
const capabilityPages = Object.fromEntries(
  readdirSync('ai-employees')
    .filter((f) => f.endsWith('.html'))
    .map((f) => [`cap-${f.replace('.html', '')}`, `ai-employees/${f}`]),
);

export default defineConfig({
  server: { port: 5173, strictPort: true },
  build: {
    rollupOptions: {
      input: { main: 'index.html', workforce: 'ai-employees.html', profile: 'profile.html', pricing: 'pricing.html', integrations: 'integrations.html', security: 'security.html', about: 'about.html', blog: 'blog.html', help: 'help.html', terms: 'terms.html', refund: 'refund-policy.html', ...capabilityPages },
    },
  },
});
