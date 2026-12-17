import json, os, zipfile, shutil
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
E='exports'
os.makedirs(E,exist_ok=True)
C={ # name: (hex, role)
 'piste':('#F5F4F1','Background base, ~70% of any screen. Calm = feels fast.'),
 'asphalte':('#0E0E10','Text, black pill buttons, hero, FAQ, footer.'),
 'rouge-depart':('#FF3D1F','Primary CTA and the one hot word/number. Max ~5% of a screen.'),
 'glow':('#FF8A00','Only inside the hero rim glow (red → orange). Never text, never fills.'),
 'bleu-permis':('#1A1F5E','Data, rankings, badges for schools/press. Trust touches only.'),
 'blanc':('#FFFFFF','Cards on piste.'),
 'gris-texte':('#6B6B73','Secondary text, mono labels.'),
 'ligne':('#E7E5E0','Hairlines and card borders.'),
 'rouge-texte':('#C42A10','Red text on light surfaces (chips) where #FF3D1F fails contrast.'),
}
F={'display':("'Barlow Condensed', 'Arial Narrow', sans-serif",'Hero only. Italic 800, UPPERCASE, leaning = motion.'),
   'serif':("'Instrument Serif', Georgia, serif",'Section headlines (h1/h2), Fastlane calm.'),
   'ui':("'Inter Tight', system-ui, sans-serif",'UI, buttons, wordmark, stats.'),
   'body':("Inter, system-ui, sans-serif",'Body copy, 16px+ on mobile.'),
   'mono':("'JetBrains Mono', ui-monospace, monospace",'Labels, chips, step numbers, data. UPPERCASE, tracked.')}
SP=[4,8,12,16,20,24,32,40,48,64,104,176]
R={'sm':8,'md':16,'card':24,'pill':999}
MO={'fast':(150,'cubic-bezier(.2,.7,.2,1)'),'base':(300,'cubic-bezier(.2,.7,.2,1)'),'slow':(550,'cubic-bezier(.2,.7,.2,1)'),'rotate-interval':(2500,'linear')}
def hx(h):
  h=h.lstrip('#');return [round(int(h[i:i+2],16)/255,4) for i in (0,2,4)]
dt={'$schema':'https://www.designtokens.org/TR/2025.10/format/',
 'color':{'$type':'color',**{k:{'$value':{'colorSpace':'srgb','components':hx(v[0]),'hex':v[0]},'$description':v[1]} for k,v in C.items()}},
 'font':{'$type':'fontFamily',**{k:{'$value':[s.strip().strip("'") for s in v[0].split(',')],'$description':v[1]} for k,v in F.items()}},
 'space':{'$type':'dimension',**{str(s):{'$value':{'value':s,'unit':'px'}} for s in SP},
   'section-mobile':{'$value':'{space.104}'},'section-desktop':{'$value':'{space.176}'}},
 'radius':{'$type':'dimension',**{k:{'$value':{'value':v,'unit':'px'}} for k,v in R.items()}},
 'duration':{'$type':'duration',**{k:{'$value':{'value':v[0],'unit':'ms'}} for k,v in MO.items()}},
 'shadow':{'$type':'shadow','nav':{'$value':{'color':'#00000012','offsetX':{'value':0,'unit':'px'},'offsetY':{'value':6,'unit':'px'},'blur':{'value':24,'unit':'px'},'spread':{'value':0,'unit':'px'}}},'lift':{'$value':{'color':'#0000000f','offsetX':{'value':0,'unit':'px'},'offsetY':{'value':2,'unit':'px'},'blur':{'value':8,'unit':'px'},'spread':{'value':0,'unit':'px'}}}},
 'easing':{'$type':'cubicBezier','standard':{'$value':[.2,.7,.2,1]}},
 'semantic':{'$type':'color','bg':{'$value':'{color.piste}'},'text':{'$value':'{color.asphalte}'},'cta':{'$value':'{color.rouge-depart}'},'cta-secondary':{'$value':'{color.asphalte}'},'muted':{'$value':'{color.gris-texte}'},'data':{'$value':'{color.bleu-permis}'}}}
json.dump(dt,open(f'{E}/tokens.dtcg.json','w'),indent=2,ensure_ascii=False)
# Figma (Tokens Studio / variables friendly: flat with type/value)
fig={'Accéléré/Core':{**{f'color/{k}':{'type':'color','value':v[0],'description':v[1]} for k,v in C.items()},
  **{f'space/{s}':{'type':'spacing','value':str(s)} for s in SP},**{f'radius/{k}':{'type':'borderRadius','value':str(v)} for k,v in R.items()},
  **{f'font/{k}':{'type':'fontFamilies','value':v[0].split(',')[0].strip("'")} for k,v in F.items()}}}
json.dump(fig,open(f'{E}/figma-tokens.json','w'),indent=2,ensure_ascii=False)
css=':root{\n'+''.join(f'  --acc-{k}:{v[0]};\n' for k,v in C.items())+''.join(f'  --acc-font-{k}:{v[0]};\n' for k,v in F.items())+''.join(f'  --acc-space-{s}:{s}px;\n' for s in SP)+''.join(f'  --acc-radius-{k}:{v}px;\n' for k,v in R.items())+''.join(f'  --acc-dur-{k}:{v[0]}ms;\n' for k,v in MO.items())+'  --acc-ease:cubic-bezier(.2,.7,.2,1);\n  --acc-shadow-nav:0 6px 24px rgba(0,0,0,.07);\n  --acc-shadow-lift:0 2px 8px rgba(0,0,0,.06);\n  --acc-section:104px;\n}\n@media(min-width:900px){:root{--acc-section:176px}}\n@media(prefers-reduced-motion:reduce){:root{--acc-dur-fast:0ms;--acc-dur-base:0ms;--acc-dur-slow:0ms}}\n'
open(f'{E}/accelere.css','w').write('/* Accéléré brand tokens · CSS variables */\n@import url("https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700;800&family=Inter:wght@400;500&family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@500;600;700&family=Barlow+Condensed:ital,wght@1,800&display=swap");\n'+css)
tw='/* Tailwind v4 · @import "tailwindcss"; @import "./accelere.tailwind.css"; */\n@theme {\n'+''.join(f'  --color-{k}: {v[0]};\n' for k,v in C.items())+''.join(f'  --font-{k}: {v[0]};\n' for k,v in F.items())+'  --radius-card: 24px;\n  --radius-pill: 999px;\n  --spacing-section: 104px;\n  --spacing-section-lg: 176px;\n  --ease-brand: cubic-bezier(.2,.7,.2,1);\n}\n/* usage: bg-piste text-asphalte, bg-rouge-depart (CTA only), font-display italic uppercase, py-section lg:py-section-lg */\n'
open(f'{E}/accelere.tailwind.css','w').write(tw)
rn='// React Native / Expo theme · import { theme } from "./accelere-theme"\n// Fonts: npx expo install @expo-google-fonts/inter-tight @expo-google-fonts/inter @expo-google-fonts/instrument-serif @expo-google-fonts/jetbrains-mono @expo-google-fonts/barlow-condensed\nexport const theme = '+json.dumps({'colors':{k.replace('-','_'):v[0] for k,v in C.items()},
 'fonts':{'display':'BarlowCondensed_800ExtraBold_Italic','serif':'InstrumentSerif_400Regular','ui':'InterTight_700Bold','uiMedium':'InterTight_500Medium','body':'Inter_400Regular','mono':'JetBrainsMono_600SemiBold'},
 'space':{str(s):s for s in SP},'radius':R,'motion':{k:v[0] for k,v in MO.items()},'easing':[.2,.7,.2,1]},indent=2)+' as const;\n'
open(f'{E}/accelere-theme.ts','w').write(rn)
react='''// Accéléré · React components (Tailwind v4 + accelere.tailwind.css)
import * as React from "react";

export function Mark({ size = 24 }: { size?: number }) {
  return (<svg width={size} height={size} viewBox="0 0 24 24" aria-hidden="true">
    <path d="M3 15h9l-2 3H1zM7 9h12l-2 3H5zM12 3h11l-2 3H10z" fill="#FF3D1F" /></svg>);
}
export function Wordmark({ dark = false }: { dark?: boolean }) {
  return (<span className={`inline-flex items-center gap-2 font-ui font-bold text-base ${dark ? "text-blanc" : "text-asphalte"}`}>
    <Mark />Accéléré</span>);
}
/** Primary CTA: red pill + arrow circle. One per screen. Label 16px+ bold (contrast 3.6:1 = large text only). */
export function CtaButton({ children, href }: { children: React.ReactNode; href: string }) {
  return (<a href={href} className="inline-flex items-center gap-3 rounded-pill bg-rouge-depart text-blanc font-ui font-semibold text-base py-2 pl-5 pr-2">
    {children}<span className="grid size-8 place-items-center rounded-full bg-white/25" aria-hidden>→</span></a>);
}
/** Secondary / nav CTA: black pill + dark arrow circle. */
export function PillButton({ children, href }: { children: React.ReactNode; href: string }) {
  return (<a href={href} className="inline-flex items-center gap-2.5 rounded-pill bg-asphalte text-blanc font-ui font-semibold text-sm py-2 pl-4 pr-2">
    {children}<span className="grid size-6 place-items-center rounded-full bg-[#2a2a2e]" aria-hidden>→</span></a>);
}
/** Floating top nav pill. The ONLY persistent CTA. Never add a sticky bottom bar. */
export function NavPill({ cta = "Mon plan", href = "#quiz" }) {
  return (<nav className="sticky top-2.5 z-10 mx-auto max-w-[820px] px-3"><div className="flex items-center justify-between rounded-pill bg-white/90 py-2 pr-2 pl-4 shadow-[0_6px_24px_rgba(0,0,0,.07)] backdrop-blur">
    <Wordmark /><PillButton href={href}>{cta}</PillButton></div></nav>);
}
/** Mono proof chip. Each chip must be TRUE and sourced. */
export function Chip({ children }: { children: React.ReactNode }) {
  return <span className="rounded-[10px] border border-[#FFD2C8] bg-blanc px-2 py-1.5 font-mono text-[11px] font-semibold uppercase tracking-[.06em] text-rouge-texte">{children}</span>;
}
/** Mono stat. placeholder=true renders a visible "à confirmer" label. */
export function Stat({ value, label, placeholder }: { value: string; label: string; placeholder?: boolean }) {
  return (<div className="text-center"><b className="block font-mono text-[22px] font-semibold">{value}</b>
    <span className="font-mono text-[9px] font-semibold uppercase tracking-[.1em] text-gris-texte">{label}{placeholder && " · à confirmer"}</span></div>);
}
/** Bell-curve hero bottom edge with red→orange rim (Fastlane-style). Put inside a relative, overflow-visible wrapper under the hero. */
export function HeroRim() {
  const pts = Array.from({ length: 101 }, (_, i) => { const x = i / 100; return `${(x * 390).toFixed(1)},${(4 + 34 * Math.exp(-(((x - 0.5) / 0.3) ** 2))).toFixed(2)}`; }).join("L");
  return (<svg viewBox="0 0 390 40" preserveAspectRatio="none" className="pointer-events-none absolute inset-x-0 -bottom-10 h-10 w-full overflow-visible" aria-hidden>
    <path d={`M0,0H390V4L${pts.split("L").reverse().join("L")}Z`} fill="#0E0E10" />
    <path d={`M${pts}`} fill="none" stroke="#FF8A00" strokeOpacity=".55" strokeWidth="10" style={{ filter: "blur(2px)" }} transform="translate(0,3)" />
    <path d={`M${pts}`} fill="none" stroke="#FF3D1F" strokeWidth="2.6" vectorEffect="non-scaling-stroke" /></svg>);
}
'''
open(f'{E}/accelere-components.tsx','w').write(react)
rem='''// Accéléré · Remotion video kit
// npm i @remotion/google-fonts
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig, Img } from "remotion";
import { loadFont as loadBarlow } from "@remotion/google-fonts/BarlowCondensed";
import { loadFont as loadInterTight } from "@remotion/google-fonts/InterTight";
import { loadFont as loadMono } from "@remotion/google-fonts/JetBrainsMono";
const { fontFamily: display } = loadBarlow("italic", { weights: ["800"] });
const { fontFamily: ui } = loadInterTight();
const { fontFamily: mono } = loadMono();

export const C = { piste: "#F5F4F1", asphalte: "#0E0E10", rouge: "#FF3D1F", glow: "#FF8A00", gris: "#6B6B73" };
export const FORMATS = { reel: { width: 1080, height: 1920, fps: 30 }, feed: { width: 1080, height: 1350, fps: 30 }, wide: { width: 1920, height: 1080, fps: 30 } };
/** Motion presets: fast in, no bounce. Speed = decisive, not playful. */
export const MOTION = { enter: { damping: 200, stiffness: 180, mass: 0.6 }, wipeFrames: 18, holdFrames: 45, ease: [0.2, 0.7, 0.2, 1] as const };

/** Hero title: Barlow Condensed italic 800 uppercase, hot line in rouge. Slides in from the left like a pass. */
export const HeroTitle: React.FC<{ line1: string; hot: string }> = ({ line1, hot }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const p = spring({ frame: f, fps, config: MOTION.enter });
  const x = interpolate(p, [0, 1], [-120, 0]);
  return (<AbsoluteFill style={{ background: C.asphalte, justifyContent: "center", padding: 80 }}>
    <div style={{ transform: `translateX(${x}px)`, opacity: p, fontFamily: display, fontStyle: "italic", fontWeight: 800, fontSize: 140, lineHeight: 1, textTransform: "uppercase", color: "#fff" }}>
      {line1}<br /><span style={{ color: C.rouge }}>{hot}</span></div></AbsoluteFill>);
};
/** Lower third: white pill, mono name label. Real names only, with signed consent. */
export const LowerThird: React.FC<{ name: string; role: string }> = ({ name, role }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const p = spring({ frame: f, fps, config: MOTION.enter });
  return (<AbsoluteFill style={{ justifyContent: "flex-end", padding: 64 }}>
    <div style={{ transform: `translateY(${(1 - p) * 40}px)`, opacity: p, alignSelf: "flex-start", background: "#fff", borderRadius: 999, padding: "18px 34px", boxShadow: "0 6px 24px rgba(0,0,0,.12)" }}>
      <div style={{ fontFamily: ui, fontWeight: 700, fontSize: 40, color: C.asphalte }}>{name}</div>
      <div style={{ fontFamily: mono, fontWeight: 600, fontSize: 22, letterSpacing: ".12em", textTransform: "uppercase", color: C.gris }}>{role}</div></div></AbsoluteFill>);
};
/** Car-wipe transition: an F1 crosses, revealing the new line behind its rear wing. carSrc = side-view F1 PNG. */
export const CarWipe: React.FC<{ oldLine: string; newLine: string; carSrc: string }> = ({ oldLine, newLine, carSrc }) => {
  const f = useCurrentFrame();
  const t = interpolate(f, [10, 10 + MOTION.wipeFrames * 2], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const s = { fontFamily: display, fontStyle: "italic" as const, fontWeight: 800, fontSize: 120, textTransform: "uppercase" as const, position: "absolute" as const, inset: 0, display: "grid", placeItems: "center" };
  return (<AbsoluteFill style={{ background: C.piste }}>
    <div style={{ ...s, color: C.asphalte, clipPath: `inset(0 0 0 ${t * 100}%)` }}>{oldLine}</div>
    <div style={{ ...s, color: C.rouge, clipPath: `inset(0 ${(1 - t) * 100}% 0 0)` }}>{newLine}</div>
    <Img src={carSrc} style={{ position: "absolute", top: "40%", width: 700, left: `${t * 130 - 40}%` }} /></AbsoluteFill>);
};
'''
open(f'{E}/accelere-remotion.tsx','w').write(rem)
shad={'$schema':'https://ui.shadcn.com/schema/registry-item.json','name':'accelere-theme','type':'registry:theme',
 'cssVars':{'theme':{'font-sans':F['body'][0],'font-heading':F['serif'][0],'radius':'1.5rem'},
  'light':{'background':'#F5F4F1','foreground':'#0E0E10','card':'#FFFFFF','card-foreground':'#0E0E10','primary':'#FF3D1F','primary-foreground':'#FFFFFF','secondary':'#0E0E10','secondary-foreground':'#FFFFFF','muted':'#EFEDE8','muted-foreground':'#6B6B73','accent':'#1A1F5E','accent-foreground':'#FFFFFF','border':'#E7E5E0','input':'#E7E5E0','ring':'#FF3D1F'}}}
json.dump(shad,open(f'{E}/shadcn-registry-item.json','w'),indent=2,ensure_ascii=False)
social=[('Instagram / Facebook post','1080×1350','4:5 feed, safe zone 60px'),('Instagram / TikTok story & reel','1080×1920','keep text inside 1080×1420 (250px top/bottom UI)'),('Square post','1080×1080','carousels'),('Open Graph / link preview','1200×630','one line + mark, no small text'),('X header','1500×500','mark left, line centre'),('LinkedIn banner','1584×396','text centre-right (avatar covers left)'),('YouTube thumbnail','1280×720','2–4 words max, Barlow'),('Meta ad landscape','1200×628','CTA in copy, not baked in')]
json.dump([{'name':a,'size':b,'notes':c} for a,b,c in social],open(f'{E}/social-sizes.json','w'),indent=2,ensure_ascii=False)
json.dump({'colors':C,'fonts':F,'space':SP,'radius':R,'motion':MO},open(f'{E}/_src.json','w'),ensure_ascii=False)
os.remove(f'{E}/_src.json')
# logo svgs
mark='<path d="M3 15h9l-2 3H1zM7 9h12l-2 3H5zM12 3h11l-2 3H10z" fill="{c}"/>'
os.makedirs('assets/logo',exist_ok=True)
for n,c in [('mark-rouge','#FF3D1F'),('mark-asphalte','#0E0E10'),('mark-blanc','#FFFFFF')]:
  open(f'assets/logo/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">{mark.format(c=c)}</svg>')
for n,tc in [('wordmark-on-light','#0E0E10'),('wordmark-on-dark','#FFFFFF')]:
  open(f'assets/logo/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 150 28"><g transform="translate(0,2)">{mark.format(c="#FF3D1F")}</g><text x="31" y="20.5" font-family="Inter Tight, Inter, Arial, sans-serif" font-weight="700" font-size="19" fill="{tc}">Accéléré</text></svg>')
