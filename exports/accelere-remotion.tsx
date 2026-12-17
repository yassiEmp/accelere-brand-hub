// Accéléré · Remotion video kit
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
