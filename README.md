# Accéléré — Brand Hub / design system

Live: https://brand.stage-permis-accelere-paris.com

Static site (no build). Vercel deploys `main` automatically.

- `index.html` — the hub (foundations, components, patterns, tools, brand context)
- `exports/` — tokens (DTCG), CSS vars, Tailwind v4, React, shadcn, Expo, Remotion, Figma, DESIGN.md, Claude skill, zips
- `llms.txt` — index for AI agents
- `scripts/gen.py` — single source of tokens. Edit it, run `python3 scripts/gen.py`, commit. (DESIGN.md, SKILL.md and zips are edited by hand / re-zipped.)


## v1.2 — pages

One page per section (`/couleur`, `/composants/bouton`, `/patterns/car-wipe`…), cleanUrls on Vercel. Edit `src/source.html` (single source) and `scripts/refs.py` (reference cards), then run `python3 scripts/split.py` to regenerate the pages. Screenshots of references live in `img/ref/`.
