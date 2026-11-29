import { readdirSync } from 'node:fs';
import { defineConfig } from 'vite';

// Every page is its own entry: home, the agents directory and one page per agent.
const agentPages = Object.fromEntries(
  readdirSync('agents')
    .filter((f) => f.endsWith('.html'))
    .map((f) => [`agent-${f.replace('.html', '')}`, `agents/${f}`]),
);

export default defineConfig({
  server: { port: 5173, strictPort: true },
  build: {
    rollupOptions: {
      input: { main: 'index.html', agents: 'agents.html', ...agentPages },
    },
  },
});
