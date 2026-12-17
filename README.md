# Accéléré — Brand Hub / design system

Live: https://brand.stage-permis-accelere-paris.com

Static site (no build). Vercel deploys `main` automatically.

- `index.html` — the hub (foundations, components, patterns, tools, brand context)
- `exports/` — tokens (DTCG), CSS vars, Tailwind v4, React, shadcn, Expo, Remotion, Figma, DESIGN.md, Claude skill, zips
- `llms.txt` — index for AI agents
- `scripts/gen.py` — single source of tokens. Edit it, run `python3 scripts/gen.py`, commit. (DESIGN.md, SKILL.md and zips are edited by hand / re-zipped.)
