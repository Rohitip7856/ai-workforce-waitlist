# Agent pages generator

All agent content lives in `agents_data.py` (one entry per agent). To change an agent's status, set `status` to `'soon'` (Coming soon), `'dev'` (In development) or `'live'` (Available), then regenerate:

```
python scripts/ai-employees/build_workforce.py . scripts/agents
```

This rewrites `agents.html` and `agents/*.html`. Do not run `build_agents.py` directly — it only provides the icon set.

> Note: `build_workforce.py` generates the live pages. It loads the icons from `build_agents.py` and the mini-visual renderers from `build_directory.py`, so keep both files. Do not run `build_directory.py` on its own: it writes the old /agents pages.

`scripts/build_profile.py .` writes `profile.html` (the /profile business profile page) from the head, nav and footer of `ai-employees.html`. Run it after `build_workforce.py`.

`scripts/build_platform.py .` writes `pricing.html`, `integrations.html` and `security.html`. Real prices, limits and integration statuses go in its PLANS / INTEGRATIONS / CONTROLS data blocks. Run it after `build_workforce.py`.

`scripts/build_home.py .` builds the homepage story sections between `<!-- HOME:START -->` and `<!-- HOME:END -->` in `index.html` (it copies the sample-workflow demo from `ai-employees.html`, so run it after `build_workforce.py`). The three AI employee marks live in `public/brand/`.

Full rebuild order: `build_workforce.py` -> `build_home.py` -> `build_profile.py` -> `build_platform.py` -> `npm run build`.

`scripts/build_pages.py .` writes the company pages: about, blog, help, terms, refund-policy (run after `build_workforce.py`).

Full rebuild order: `build_workforce.py` -> `build_home.py` -> `build_profile.py` -> `build_platform.py` -> `build_pages.py` -> `npm run build`.

## Maintenance

- `python scripts/purge_css.py .` lists CSS rules whose classes are used nowhere (HTML, src/*.js, generators); add `--write` to remove them. Check the pages afterwards.
- Spam protection lives in `supabase/migrations/20261130_spam_protection.sql` (database rules) and `src/signup.js` (honeypot, timing, disposable domains, attempt limit). Keep the two disposable-domain lists in sync.
