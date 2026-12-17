// Accéléré · React components (Tailwind v4 + accelere.tailwind.css)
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
