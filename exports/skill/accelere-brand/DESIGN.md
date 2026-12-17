---
name: Accéléré
version: 1.0.0
updated: 2026-12-17
site: https://stage-permis-accelere-paris.com
hub: https://brand.stage-permis-accelere-paris.com
colors:
  piste: "#F5F4F1"        # background base, ~70%
  asphalte: "#0E0E10"     # text, black pills, hero, FAQ, footer
  rouge-depart: "#FF3D1F" # primary CTA + one hot word. MAX ~5% of a screen
  glow: "#FF8A00"         # hero rim glow only
  bleu-permis: "#1A1F5E"  # data, ranking, school badges only
  blanc: "#FFFFFF"        # cards
  gris-texte: "#6B6B73"   # secondary text, mono labels
  ligne: "#E7E5E0"        # hairlines
  rouge-texte: "#C42A10"  # red text on light (chips)
typography:
  display: { family: "Barlow Condensed", weight: 800, style: italic, case: uppercase, use: "hero headline only" }
  serif: { family: "Instrument Serif", weight: 400, use: "h1/h2 section headlines" }
  ui: { family: "Inter Tight", weight: [500, 600, 700, 800], use: "buttons, wordmark, UI" }
  body: { family: "Inter", weight: [400, 500], size-min: 16px }
  mono: { family: "JetBrains Mono", weight: [600, 700], case: uppercase, tracking: 0.12em, use: "labels, chips, step numbers, stats" }
spacing: [4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 104, 176]
section-padding: { mobile: 104px, desktop: 176px }
radius: { sm: 8px, md: 16px, card: 24px, pill: 999px }
shadow: { nav: "0 6px 24px rgba(0,0,0,.07)", lift: "0 2px 8px rgba(0,0,0,.06)" }
motion: { fast: 150ms, base: 300ms, slow: 550ms, easing: "cubic-bezier(.2,.7,.2,1)", reduced-motion: "show final state, no movement" }
---

# Accéléré — DESIGN.md

## Overview
Accéléré sells the accelerated driving licence in Paris (partner school Dynastie): **"Ton permis en 2 semaines. Pas en 8 mois."** Brand line: **"Passe la 5e."** Direction "Pole": a dark Ferrari-style motion-blur hero, then a calm light Fastlane-style body. Fast + premium, the empty corner of a market where everyone is blue and playful (Ornikar, Stych, En Voiture Simone).
Always-rules: one focal element per screen · red only on the CTA and one hot word · every claim has a number or a source · no fake urgency · no sticky bottom bar · AI images labelled.

## Colors
Piste #F5F4F1 is the base (~70%). Asphalte #0E0E10 for text and black pill buttons. Rouge départ #FF3D1F max ~5% of any screen: the primary CTA and the one hot word/number. Glow #FF8A00 only in the hero rim (red → orange). Bleu permis #1A1F5E only for data/ranking/badges. No gradients except the hero rim and photo overlays. No purple, no blue-purple "AI" looks.
Contrast: asphalte on piste 18:1; white on rouge 3.6:1 → CTA labels 16px+ bold only; red text on light uses #C42A10.

## Typography
Hero: Barlow Condensed italic 800 UPPERCASE, 2–3 lines, last line in rouge ("PAS EN 8 MOIS."). Section titles: Instrument Serif 400, 40px mobile / 56px desktop. UI: Inter Tight 600–800. Body: Inter 16px+. Labels/stats: JetBrains Mono 600 uppercase, letter-spacing .12em. No orphan words: use &nbsp; in "24&nbsp;h", "2&nbsp;semaines", "1&nbsp;799&nbsp;€".

## Layout
Mobile-first (390px). Sections 104px vertical padding mobile, 176px ≥900px. h2 margins 16/24 (desktop 20/32). Cards padding 24 / gap 24 (desktop 32/32), radius 24. Floating white top nav pill with the only persistent CTA ("Mon plan →"). No sticky bottom bar, no pop-ups.
Hero: full-bleed dark motion-blur photo, bottom edge is a bell curve (flat at edges, dips ~34px mid) traced by a 2.6px #FF3D1F line + soft #FF8A00 glow, sitting on piste.

## Elevation & Depth
Flat. Nav pill: 0 6px 24px rgba(0,0,0,.07). Cards: 1px #E7E5E0 border, no heavy shadow.

## Shapes
Pills (999px) for buttons and chips; arrow-in-a-circle on every primary button. Cards 24px. Leaning three-bar mark (speed).

## Motion & Micro-interaction
Scroll-linked, never autoplaying movement except the headline rotator (2.5s). Easing cubic-bezier(.2,.7,.2,1); 150/300/550ms. Car-wipe hero: F1 crosses on scroll and reveals the new line. Road steps: top-view F1 drives down a road as you scroll. prefers-reduced-motion: final state, static.

## Voice & Content Strategy
French, "tu" for students (17–25), "vous" for parents/schools/press. Like a trusted moniteur who is also your big brother: direct, calm, numbers not adjectives. Short sentences with a full stop. Name the fear, then answer it.
Do: "Ton permis en 2 semaines." · "On te rappelle sous 24 h." · "Peur de rater ? On cale l'examen quand tu es prêt."
Don't: "!!!", "offre limitée", "le meilleur de France", "contactez-nous pour un devis".
Facts: 1 799 € tout compris · 2 semaines · date d'examen garantie par écrit · moniteur dédié · paiement en plusieurs fois. "8 mois" must read "jusqu'à 8 mois" with source (Le Parisien 11/10/2025; Sénat, question écrite C. Dumas 9/10/2025). Pass rate, Google rating, "examen inclus": TO CONFIRM — never invent.

## Components
NavPill · CtaButton (red pill + arrow circle) · PillButton (black) · Chip (mono, red-text on white) · Stat (mono) · Hero with bell rim · Muse headline (3D clay tokens inline at 0.95em, rotating last phrase) · Road steps (numbered, mini-UI card 4:3, top-view road) · Formule cards (vehicle ladder: trottinette → scooter → voiture → F1; Accéléré = F1 with solid red border) · Car-wipe hero · Stories bento (one dark block, red pill buttons) · Dark FAQ · F1 blur footer · School badge ("Top 3 réussite", bleu permis/red border).

## Do's and Don'ts
Do: one focal element; real numbers with sources; label placeholders ("à confirmer"); label AI images ("Image IA · ambiance"); real people only with signed image-rights release.
Don't: gradients/isometric/purple-blue; emoji as icons; fake testimonials or names; countdowns; sticky bottom bars; red body text or red backgrounds; more than one red CTA per screen.
