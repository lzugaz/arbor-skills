---
name: color-palette
description: Create or fix a UI color palette — brand, neutral and semantic colors with tint/shade scales, light and dark mode, and verified WCAG contrast pairs — delivered as design tokens or CSS variables. Use when the user needs colors for an app, website or brand, or says their colors look off, clash, or fail contrast.
---

# UI color palette

A usable palette is a system, not a list of nice colors: each color has a role, a scale of steps, and known-good text pairings. Most palette problems come from too many accent colors, grays with no relationship to the brand, and contrast nobody checked.

## Build the system

1. **Roles**: one primary (brand/action), at most one secondary accent, a neutral scale, and semantic colors (success, warning, danger, info). Fewer accents make interfaces calmer and the primary action clearer.
2. **Scales**: 10 steps per color (50, 100…900). Generate them in a perceptual space (OKLCH) so lightness steps look even; adjust lightness in roughly even steps and keep chroma moderate at the extremes so tints don't go chalky and shades don't go muddy.
3. **Neutrals**: tint the grays slightly toward the primary hue (a small amount of chroma). Pure gray next to a saturated brand color tends to look dead.
4. **Contrast pairs**: compute and list WCAG ratios for every pairing you recommend: body text on background (≥ 4.5:1), large text and UI borders (≥ 3:1), and text on the primary button. Show the computed numbers rather than claiming they pass.
5. **Dark mode**: don't just invert. Use dark neutral backgrounds (not pure black), lower the chroma of accents slightly, and re-check every contrast pair.

## Output

- Swatches as a table (role, step, hex, OKLCH)
- Recommended pairings with contrast ratios
- Tokens ready to paste, e.g.:

```css
:root {
  --color-primary-500: #...;
  --color-text: var(--color-neutral-900);
  --color-bg: var(--color-neutral-50);
}
```

- One or two sentences on the palette's personality and where each color should and shouldn't be used.
