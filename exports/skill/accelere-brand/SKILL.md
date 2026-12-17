---
name: accelere-brand
description: Apply the Accéléré brand (stage-permis-accelere-paris.com, accelerated driving licence in Paris) to any web page, app screen, ad, social post, video or French copy. Use whenever creating or reviewing design, UI code, marketing copy or images for Accéléré / Permis accéléré Paris.
license: Proprietary, Nove AI
---

# Accéléré brand

Read `DESIGN.md` (same folder or https://brand.stage-permis-accelere-paris.com/exports/DESIGN.md) for full tokens. Tokens: `tokens.dtcg.json`. CSS: `accelere.css`. Tailwind v4: `accelere.tailwind.css`.

## Always
1. Palette only: piste #F5F4F1 (base ~70%), asphalte #0E0E10, rouge départ #FF3D1F (CTA + one hot word, ≤5%), glow #FF8A00 (hero rim only), bleu permis #1A1F5E (data/badges only).
2. Fonts: Barlow Condensed italic 800 caps (hero only) · Instrument Serif (section titles) · Inter Tight (UI) · Inter (body) · JetBrains Mono caps (labels/stats).
3. One focal element per screen. One red CTA per screen, pill + arrow circle.
4. Top floating nav pill is the only persistent CTA. Never a sticky bottom bar or pop-up.
5. Copy in French, "tu" to students, "vous" to parents/schools. Short sentences, numbers over adjectives.
6. Promise = "2 semaines". "8 mois" → always "jusqu'à 8 mois" + source.
7. Never invent stats, ratings, names or testimonials. Unconfirmed → visible "à confirmer".
8. AI images = atmosphere only, labelled "Image IA". Real people need a signed droit-à-l'image release.
9. Respect prefers-reduced-motion.

## Check before delivering
- Count red areas: only CTA + one hot word?
- Any gradient other than the hero rim? Remove it.
- Any claim without a number/source? Fix or label.
- Orphan words? Use &nbsp; ("24&nbsp;h").
- 390px: no horizontal scroll.
