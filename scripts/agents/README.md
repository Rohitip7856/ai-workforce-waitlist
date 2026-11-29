# Agent pages generator

All agent content lives in `agents_data.py` (one entry per agent). To change an agent's status, set `status` to `'soon'` (Coming soon), `'dev'` (In development) or `'live'` (Available), then regenerate:

```
python scripts/agents/build_directory.py . scripts/agents
```

This rewrites `agents.html` and `agents/*.html`. Do not run `build_agents.py` directly — it only provides the icon set.
