// React Native / Expo theme · import { theme } from "./accelere-theme"
// Fonts: npx expo install @expo-google-fonts/inter-tight @expo-google-fonts/inter @expo-google-fonts/instrument-serif @expo-google-fonts/jetbrains-mono @expo-google-fonts/barlow-condensed
export const theme = {
  "colors": {
    "piste": "#F5F4F1",
    "asphalte": "#0E0E10",
    "rouge_depart": "#FF3D1F",
    "glow": "#FF8A00",
    "bleu_permis": "#1A1F5E",
    "blanc": "#FFFFFF",
    "gris_texte": "#6B6B73",
    "ligne": "#E7E5E0",
    "rouge_texte": "#C42A10"
  },
  "fonts": {
    "display": "BarlowCondensed_800ExtraBold_Italic",
    "serif": "InstrumentSerif_400Regular",
    "ui": "InterTight_700Bold",
    "uiMedium": "InterTight_500Medium",
    "body": "Inter_400Regular",
    "mono": "JetBrainsMono_600SemiBold"
  },
  "space": {
    "4": 4,
    "8": 8,
    "12": 12,
    "16": 16,
    "20": 20,
    "24": 24,
    "32": 32,
    "40": 40,
    "48": 48,
    "64": 64,
    "104": 104,
    "176": 176
  },
  "radius": {
    "sm": 8,
    "md": 16,
    "card": 24,
    "pill": 999
  },
  "motion": {
    "fast": 150,
    "base": 300,
    "slow": 550,
    "rotate-interval": 2500
  },
  "easing": [
    0.2,
    0.7,
    0.2,
    1
  ]
} as const;
