# lojo — Design system & presentation guide

Everything you need to make a lojo presentation (or any lojo document) on-brand: logo, colours, type, spacing and slide patterns.

**Source of truth:** this file is generated from the **lojo design system in Figma** — every value below is a Figma variable or style, and colours are verified against the *Sales pitch v48* deck.

| | Link |
|---|---|
| Figma theme — variables, styles, foundations | https://www.figma.com/design/ab6dZzgTFn3PUQioFen49M/new-system |
| Logo guidelines (Figma) | https://www.figma.com/design/ab6dZzgTFn3PUQioFen49M/new-system?node-id=23-67 |
| Reference deck | `lojo — Sales pitch v48 (landing colors).pdf` |

> Token names are written as `group/name` (Figma) with the CSS variable in brackets, e.g. `bg/brand` (`--color-bg-brand`). If a value here ever disagrees with Figma, Figma wins.

---

## 1. The 10 rules

1. Slides are **16:9, 1920 × 1080**. Background `bg/canvas` **#FEFEFD**.
2. Headings in **Outfit** (`font/display`), text in **Manrope** (`font/body`).
3. Text colour is ink `text/primary` **#221D1A** — never pure black.
4. **Rose #C63C54** (`bg/brand`, `text/brand`) is the one strong colour: logo, labels, numbers, primary button.
5. One highlight phrase per slide at most, in `text/brand-highlight` **#E45A72**.
6. Labels are **Eyebrow** style: UPPERCASE, +12% letter-spacing, rose.
7. Content lives in **rounded cards**: white + border, soft rose, or soft mint.
8. **Mint** = the solution / "your company" voice. Rose-soft = the problem.
9. Content slides show the **`lojo.` wordmark bottom-left** and **page number bottom-right**.
10. Use the logo files as delivered — never recolour, stretch, rotate or add effects.

---

## 2. Logo

Figma components (page *Foundations* → frame **lojo / Logo guidelines**):

| Component | Use for | File |
|---|---|---|
| `Logo/App icon` — **primary** | Cover & title slides, avatars, favicon, product sidebar | `assets/lojo-app-icon.svg` |
| `Logo/App icon outline` — secondary | Cover slide (as in v48), large decorative use | `assets/lojo-app-icon-outline.svg` |
| `Logo/Cloud mark` | Next to text, website header, light backgrounds only | `assets/lojo-cloud-mark.svg` |

Originals: `lojo-branding/SVG/Asset 1–3.svg` (identical artwork).
Colours are fixed to `rose/500` **#C63C54** and `neutral/0` **#FFFFFF** — they do **not** change in dark mode.

**Wordmark `lojo.`** — Outfit Bold, lowercase, `text/primary` #221D1A; the full stop is a dot in `rose/400` **#E45A72**. On the cover, place it to the right of the app icon with its cap height ≈ icon height.

**Clear space** — ¼ of the mark's width on every side (40 px around a 160 px icon).
**Minimum size** — 24 px on slides and screens; 16 px only for favicons. Cover icon ≈ 110–120 px.

| Background | Allowed mark |
|---|---|
| `bg/canvas`, `bg/surface` | Any |
| `bg/brand-soft`, `bg/brand-faint`, `bg/peach-soft` | App icon, cloud mark |
| `bg/inverse` (dark ink) | App icon only |
| `bg/brand` (rose) | ❌ none |

**Don't:** ❌ recolour · ❌ rotate / stretch / crop · ❌ add shadows or glows · ❌ place on low-contrast or busy backgrounds.

---

## 3. Colour

### 3.1 Semantic tokens — use these

| Token | CSS | Light | Dark | Use in slides |
|---|---|---|---|---|
| `bg/canvas` | `--color-bg-canvas` | `#FEFEFD` neutral/25 | `#100D0C` | Slide background |
| `bg/surface` | `--color-bg-surface` | `#FFFFFF` neutral/0 | `#181412` | Cards, secondary button |
| `bg/subtle` | `--color-bg-subtle` | `#F8F6F5` neutral/50 | `#221D1A` | Quiet panels, notes |
| `bg/brand` | `--color-bg-brand` | `#C63C54` rose/500 | `#E45A72` | Primary button, icon circles |
| `bg/brand-hover` | `--color-bg-brand-hover` | `#A82E45` rose/600 | `#EE8FA0` | Hover / pressed |
| `bg/brand-soft` | `--color-bg-brand-soft` | `#FEE9E6` rose/50 | `#3A1018` | Problem cards, callout bars, icon tiles, CTA panel |
| `bg/brand-faint` | `--color-bg-brand-faint` | `#FFF2EF` rose/25 | `#3A1018` | Very light rose areas |
| `bg/peach-soft` | `--color-bg-peach-soft` | `#FFD9D1` peach/100 | `#3A2620` | Decorative circles only |
| `bg/accent` | `--color-bg-accent` | `#1E7A5C` mint/500 | `#7FC7A9` | Strong mint fills (rare) |
| `bg/accent-soft` | `--color-bg-accent-soft` | `#E4F5EF` mint/50 | `#0A2A21` | Solution cards, summary banners |
| `bg/inverse` | `--color-bg-inverse` | `#221D1A` neutral/900 | `#F8F6F5` | Dark sections |
| `text/primary` | `--color-text-primary` | `#221D1A` neutral/900 | `#F8F6F5` | Titles, headings, bold text |
| `text/secondary` | `--color-text-secondary` | `#5E5552` neutral/600 | `#D6CCC8` | Subtitles, body |
| `text/tertiary` | `--color-text-tertiary` | `#776C68` neutral/500 | `#B3A7A3` | Captions, sources, page numbers |
| `text/brand` | `--color-text-brand` | `#C63C54` rose/500 | `#EE8FA0` | Eyebrows, big numbers, links |
| `text/brand-highlight` | `--color-text-brand-highlight` | `#E45A72` rose/400 | `#E45A72` | One highlight phrase in a headline |
| `text/accent` | `--color-text-accent` | `#1E7A5C` mint/500 | `#7FC7A9` | Labels / icons on mint cards |
| `text/on-accent-soft` | `--color-text-on-accent-soft` | `#3F4A45` mint/800 | `#D8F1E7` | Body text on mint cards |
| `text/on-brand` | `--color-text-on-brand` | `#FFFFFF` | `#100D0C` | Text on rose |
| `text/inverse` | `--color-text-inverse` | `#FFFFFF` | `#221D1A` | Text on dark |
| `border/default` | `--color-border-default` | `#EEE5E2` neutral/200 | `#332D2A` | Card borders, dividers |
| `border/strong` | `--color-border-strong` | `#D6CCC8` neutral/300 | `#463F3C` | Inputs, emphasis |
| `border/brand` | `--color-border-brand` | `#F7C3CC` rose/200 | `#862437` | Rose-outlined cards |
| `border/accent` | `--color-border-accent` | `#D8F1E7` mint/100 | `#135241` | Mint card border |
| `border/focus` | `--color-border-focus` | `#C63C54` rose/500 | `#E45A72` | Focus ring |
| `status/success` · `-soft` | `--color-status-success` | `#1E7A5C` · `#E4F5EF` | `#7FC7A9` · `#0A2A21` | Positive |
| `status/warning` · `-soft` | `--color-status-warning` | `#D99A2B` · `#FBF1DE` | `#D99A2B` · `#3A2620` | Caution |
| `status/error` · `-soft` | `--color-status-error` | `#C64545` · `#FBE9E7` | `#EE8FA0` · `#3A1018` | Errors |
| `status/info` · `-soft` | `--color-status-info` | `#3E6FA6` · `#E8EFF7` | `#3E6FA6` · `#221D1A` | Info |

Presentations use the **Light** column.

### 3.2 Card pairings

| Card | Fill | Border | Label | Body |
|---|---|---|---|---|
| Neutral | `bg/surface` #FFFFFF | `border/default` #EEE5E2 | `text/brand` #C63C54 | `text/secondary` #5E5552 |
| Problem (rose) | `bg/brand-soft` #FEE9E6 | — | `text/brand` #C63C54 | `text/primary` #221D1A |
| Solution (mint) | `bg/accent-soft` #E4F5EF | `border/accent` #D8F1E7 | `text/accent` #1E7A5C | `text/on-accent-soft` #3F4A45 |
| Primary button | `bg/brand` #C63C54 | — | — | `text/on-brand` #FFFFFF |
| Secondary button | `bg/surface` #FFFFFF | — | — | `text/primary` #221D1A |

Balance: ~80% canvas/white · 10% ink text · 7% soft rose/mint · 3% rose.

### 3.3 Primitive palette (reference only)

| Ramp | 25 | 50 | 100 | 200 | 300 | 400 | 500 | 600 | 700 | 800 | 900 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **rose** | FFF2EF | FEE9E6 | FBDDE1 | F7C3CC | EE8FA0 | E45A72 | **C63C54** | A82E45 | 862437 | 621B29 | 3A1018 |
| **peach** | | FFF1EC | FFD9D1 | FFC6B8 | FFB199 | | | | | | 3A2620 |
| **mint** | F2FBF7 | E4F5EF | D8F1E7 | B5E2CF | 7FC7A9 | | **1E7A5C** | 186650 | 135241 | 3F4A45 | 0A2A21 |

| neutral | 0 | 25 | 50 | 100 | 200 | 300 | 400 | 500 | 600 | 700 | 800 | 900 | 950 | 990 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | FFFFFF | FEFEFD | F8F6F5 | F3EEEC | EEE5E2 | D6CCC8 | B3A7A3 | 776C68 | 5E5552 | 463F3C | 332D2A | **221D1A** | 181412 | 100D0C |

Status: amber 500 `D99A2B` / 50 `FBF1DE` · red 500 `C64545` / 50 `FBE9E7` · blue 500 `3E6FA6` / 50 `E8EFF7`.

---

## 4. Typography

Fonts (free): **Outfit** https://fonts.google.com/specimen/Outfit · **Manrope** https://fonts.google.com/specimen/Manrope

| Variable | Website (marketing & decks) | App (product UI) |
|---|---|---|
| `font/display` | Outfit | Outfit |
| `font/body` | Manrope | Manrope |

### 4.1 Text styles (Figma)

| Style | Font | Weight | Website | App | Line height | Tracking |
|---|---|---|---|---|---|---|
| Display/XL | Outfit | Bold | 72 | 40 | 105% | −2.5% |
| Display/L | Outfit | Bold | 56 | 32 | 108% | −2% |
| Heading/H1 | Outfit | Bold | 44 | 28 | 110% | −2% |
| Heading/H2 | Outfit | Bold | 32 | 22 | 115% | −1.5% |
| Heading/H3 | Outfit | SemiBold | 24 | 18 | 125% | −1% |
| Heading/H4 | Outfit | SemiBold | 18 | 16 | 130% | −0.5% |
| Body/L | body | Regular | 18 | 16 | 155% | 0 |
| Body/M | body | Regular | 16 | 14 | 150% | 0 |
| Body/M Strong | body | SemiBold | 16 | 14 | 150% | 0 |
| Body/S | body | Regular | 14 | 13 | 150% | 0 |
| Label/M | body | SemiBold | 14 | 13 | 130% | 0 |
| Label/S | body | Medium | 12 | 12 | 130% | 0 |
| Eyebrow | body | SemiBold | 13 | 11 | 120% | +12%, UPPERCASE |

### 4.2 Slide sizes (1920 × 1080)

Slides are viewed from a distance, so use the Website styles scaled up. Same fonts, weights, line heights and tracking as above.

| Slide role | Based on style | Size | Colour |
|---|---|---|---|
| Cover headline | Display/XL | 88 px | `text/primary` + one phrase `text/brand-highlight` |
| Slide title | Display/XL | 72 px | `text/primary` |
| Big number | Display/L | 64–72 px | `text/brand` |
| Card title | Heading/H3 | 28 px | `text/primary` |
| Subtitle | Body/L | 30 px | `text/secondary` |
| Body | Body/M | 24 px | `text/secondary` |
| Eyebrow / label | Eyebrow | 22 px | `text/brand` (mint cards: `text/accent`) |
| Button | Label/M (Bold) | 26 px | see §3.2 |
| Footer, page number, source | Label/S | 20–22 px | `text/tertiary` |

Writing: sentence case titles ending with a full stop ("Knowledge drift is revenue drift."). Summary lines start with a bold phrase in `text/primary`, then continue in `text/secondary`.

---

## 5. Spacing, radius, elevation

| Spacing | 2xs | xs | sm | md | lg | xl | 2xl | 3xl | 4xl | 5xl | 6xl | 7xl |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| px | 2 | 4 | 8 | 12 | 16 | 20 | 24 | 32 | 40 | 48 | 64 | 80 |

CSS: `--space-{name}`. 4-pt base.

| Radius | none | sm | md | lg | xl | full |
|---|---|---|---|---|---|---|
| px | 0 | 6 | 10 | 16 | 24 | 999 |

CSS: `--radius-{name}`. Cards `radius/lg`–`radius/xl`; logo tile and big panels `radius/xl`; buttons `radius/full`.

| Shadow | Value (ink #221D1A) | Use |
|---|---|---|
| Shadow/SM | `0 1px 2px rgba(34,29,26,.06)` | Cards on slides |
| Shadow/MD | `0 2px 4px rgba(34,29,26,.04), 0 8px 24px rgba(34,29,26,.06)` | Menus, floating cards |
| Shadow/LG | `0 4px 8px rgba(34,29,26,.05), 0 20px 48px rgba(34,29,26,.10)` | Dialogs, product screenshots |

---

## 6. Slide layout

**Grid:** margins 128 px left/right, ~110 px top · gutter `spacing/2xl` 24 px · 2, 3 or 4 equal columns · footer baseline ≈ 1010 px.

**Components**

| Component | Spec |
|---|---|
| Card | Radius `radius/xl` 24, padding `spacing/3xl` 32, fill/border per §3.2, optional Shadow/SM |
| Icon tile | 56 × 56, radius `radius/md`–`lg`, fill `bg/brand-soft` (on mint cards: `bg/surface`), 24 px line icon in `text/brand` / `text/accent` |
| Icon circle | 56 px circle, `bg/brand`, white line icon — leads a callout bar |
| Callout bar | Full width, `radius/xl`, `bg/brand-soft` (problem) or `bg/accent-soft` (summary); icon circle + Eyebrow + one bold line |
| Stat row | Neutral card; each stat = big number in `text/brand` + 3-line Body in `text/secondary`; source in Eyebrow + `text/tertiary` |
| Buttons | Pills, 68 px high, `radius/full`, horizontal padding 44 |
| Decorative circles | Large circles bleeding off a corner in `bg/peach-soft`, `bg/brand-soft` or `bg/accent-soft`; max 2 per slide; never behind body text |
| Icons | One thin-line set (e.g. Lucide), 1.5–2 px stroke |

**Slide types (from v48)**

| Slide | Structure |
|---|---|
| Cover | Centred app icon + `lojo.` → headline with one highlight phrase → subtitle · peach circle top-right · footer: deck name left, page no. right |
| Problem | Title + subtitle → rose callout bar → 3–4 neutral cards → bold summary line |
| Three pillars | Title + subtitle → 3 cards (problems neutral, answer in mint) → mint summary banner |
| Proof | Stat row with 3 rose numbers + source |
| Closing CTA | `bg/brand-soft` panel with peach + mint circles, centred headline, subtitle, primary + secondary pills; addresses below |

---

## 7. Copy & contact

- Voice: short, confident, concrete. The customer's problem first, lojo as the answer.
- Tagline: **Your company brain. Always right, always up to date.**
- Closing: **Give your company a brain.** · CTA **Book a demo** · **hello@lojo.ai**
- **Lojo Technology Inc.** — 5432 Geary Blvd, San Francisco, CA 94121
- **Lojo Technology FZ-LLC** — Boulevard Plaza Tower 2, Floor 22 (Office 2203), Sheikh Mohammed bin Rashid Boulevard, Downtown Dubai, Dubai, United Arab Emirates

---

## 8. Copy-paste

**Slides theme colours (Google Slides / Keynote / PowerPoint)**

| Slot | Token | Hex |
|---|---|---|
| Dark 1 / text | `text/primary` | `#221D1A` |
| Light 1 / background | `bg/canvas` | `#FEFEFD` |
| Dark 2 | `text/secondary` | `#5E5552` |
| Light 2 | `bg/brand-soft` | `#FEE9E6` |
| Accent 1 | `bg/brand` | `#C63C54` |
| Accent 2 | `text/brand-highlight` | `#E45A72` |
| Accent 3 | `text/accent` | `#1E7A5C` |
| Accent 4 | `bg/accent-soft` | `#E4F5EF` |
| Accent 5 | `bg/peach-soft` | `#FFD9D1` |
| Accent 6 | `text/tertiary` | `#776C68` |
| Hyperlink | `text/brand` | `#C63C54` |

**CSS (Light / Website)**

```css
:root {
  /* colour */
  --color-bg-canvas: #FEFEFD;      --color-bg-surface: #FFFFFF;     --color-bg-subtle: #F8F6F5;
  --color-bg-brand: #C63C54;       --color-bg-brand-hover: #A82E45; --color-bg-brand-soft: #FEE9E6;
  --color-bg-brand-faint: #FFF2EF; --color-bg-peach-soft: #FFD9D1;
  --color-bg-accent: #1E7A5C;      --color-bg-accent-soft: #E4F5EF; --color-bg-inverse: #221D1A;
  --color-text-primary: #221D1A;   --color-text-secondary: #5E5552; --color-text-tertiary: #776C68;
  --color-text-brand: #C63C54;     --color-text-brand-highlight: #E45A72;
  --color-text-accent: #1E7A5C;    --color-text-on-accent-soft: #3F4A45;
  --color-text-on-brand: #FFFFFF;  --color-text-inverse: #FFFFFF;
  --color-border-default: #EEE5E2; --color-border-strong: #D6CCC8; --color-border-brand: #F7C3CC;
  --color-border-accent: #D8F1E7;  --color-border-focus: #C63C54;
  /* type */
  --font-display: "Outfit", sans-serif;
  --font-body: "Manrope", sans-serif;
  /* space & radius */
  --space-xs: 4px; --space-sm: 8px; --space-md: 12px; --space-lg: 16px; --space-xl: 20px;
  --space-2xl: 24px; --space-3xl: 32px; --space-4xl: 40px; --space-5xl: 48px; --space-6xl: 64px; --space-7xl: 80px;
  --radius-sm: 6px; --radius-md: 10px; --radius-lg: 16px; --radius-xl: 24px; --radius-full: 999px;
}
```

---

## 9. Checklist before sharing

- [ ] 1920 × 1080, background `bg/canvas` #FEFEFD
- [ ] Outfit headings, Manrope text (no system fonts)
- [ ] Only semantic colours from §3.1; rose used sparingly
- [ ] Logo from `assets/`, unchanged, with clear space
- [ ] `lojo.` bottom-left + page number bottom-right on content slides
- [ ] Mint only for the solution; rose-soft for the problem
- [ ] No rose or grey text on rose fills
