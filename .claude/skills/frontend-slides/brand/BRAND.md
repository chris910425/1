# Personal Brand System — MSBT Blockchain Decks

This is the user's own design system. It is the **default look for every deck** this skill generates, unless the user explicitly asks for a different style (a preset, a bold template, or "something new"). In that case, fall back to the normal Phase 2 style discovery.

Context: the user is an MSBT (Master of Science in Blockchain Technology) student at NTU. Most decks are school projects, seminars, and research presentations on blockchain, digital assets, and fintech. The tone is **academic but modern**: credible enough for a lecturer, sharp enough to stand out from default slide templates.

The brand is one shared rulebook plus **three themes**. The themes are deliberately different so the user can choose a voice per deck; the shared rules keep them recognizably "the same person's work".

---

## 1. Shared Rules (apply to every theme — MANDATORY)

### Accent color: sparingly
- **One accent moment per slide.** Examples: the final period of a headline, one highlighted word, the one active block in a chain, one key number, the single "winner" column in a table.
- Never use the accent for body text, full backgrounds, or more than one card per slide.
- Charts: draw everything in ink/muted tones; use the accent only for the series or bar the slide is about.

### Motion: subtle
- Default entrance: fade + 24–36px rise, `cubic-bezier(0.16, 1, 0.3, 1)`, 0.8–0.9s, staggered by ~0.12–0.15s.
- At most **one signature effect per deck** (e.g. the chain blocks linking, a node diagram drawing in). No count-ups on every slide, no bouncing.
- **Continuous motion** is limited to: the Terminal status dot, and four user-approved ambient components: `chainloop`, `glyphmatrix`, `morphtext` with `data-loop`, and `videotext`. Use one of them on a title/section slide (or as a faint background band or field), at most one ambient component per slide; both pause automatically when their slide is not visible. `glyphmatrix` stays faint and sits behind text, never under body copy.
- Always keep `prefers-reduced-motion` support.

### Slide chrome
- **Title slide:** may show course line (`MSBT · <course or seminar name>`), group/presenter, and date. Use placeholders like `Your Name` / `Group 00` if the user did not supply them — never guess a name.
- **All other slides:** a small header showing **the deck title only**. No slide numbers, no presenter name, no course name inside the slide. (A page counter in the deck controls outside the stage is fine.)
- Header typography: the theme's mono font, ~20px, uppercase, letter-spacing 0.12–0.18em, muted color.

### Light and dark
- Every theme defines both variants via CSS variables. Light is `:root`, dark is `:root.dark`.
- Default: **light** for reading-first / handout decks, **dark** for speaker-led decks shown on a screen. If the user states a preference, follow it.
- Include a `D` key toggle so the user can flip modes while presenting. Ship both variants in the same file.

### Content voice
- Blockchain-native visual metaphors are welcome but must stay restrained: chained blocks, hash snippets (`0x9f…a31c`), node/network diagrams, block grids. Max one such device per slide.
- No crypto clichés: no glowing coins, no neon "to the moon" gradients, no stock-photo bitcoins, no purple-on-white gradients.
- Never fabricate citations or data. If a statistic is illustrative, mark it as such or ask the user for the real figure.

### Fixed stage
All existing frontend-slides rules still apply: 1920×1080 stage scaled as a whole, full `viewport-base.css`, no overflow, no overlapping panels, and verify with screenshots. Brand rules add identity; they never override the fitting rules.

---

## 2. Choosing a Theme

| Theme | Voice | Pick when |
| --- | --- | --- |
| **Ledger** | Technical, precise, research-report | Technical deep-dives, protocol/architecture explainers, data-heavy or reading-first decks. **Default if nothing else fits.** |
| **Editorial** | Academic, warm, considered | Policy, regulation, economics, literature reviews, case studies, essays-as-slides. |
| **Terminal** | Bold, crypto-native, energetic | Pitches, hackathons, product demos, debates, anything that should feel punchy. |
| **Slate** | Calm, organic, photo-led | Personal stories, life-in-Singapore, culture, portfolio-style decks with strong photos. |
| **Heritage** | Classical, warm, archival | History, law, heritage, research proposals, anything that should feel scholarly and timeless. |
| **Index** | Swiss pitch document: confident, minimal, data-forward | Business cases, pitches, project reports, metrics-heavy decks, anything that should feel like a design-studio proposal. |

Selection flow:
1. If the user names a theme → use it.
2. Otherwise infer from the topic and purpose using the table above, **tell the user which theme you chose and why in one line**, and proceed. Do not run the 3-preview style discovery for brand decks.
3. If the user says "show me options" → render the title slide in all three themes (light + dark) and let them pick.

All theme colors and fonts are also available as ready-to-use CSS variables in `brand/tokens.css` (`<html data-theme="ledger|editorial|terminal">`, plus `class="dark"`). Use it for every brand deck so the component library matches.

Reference implementations live in `brand/themes/` (`ledger.html`, `editorial.html`, `terminal.html` title slides, and `index.html`, a 6-slide reference deck). Read the chosen theme's file before generating; reuse its tokens, fonts and components. Do not copy its demo text.

---

## 3. Theme: Ledger

**Personality:** Swiss-grid precision meets a block explorer. Heavy grotesk headlines, generous whitespace, one electric-blue signal.

**Fonts** (Google Fonts): `family=Archivo:wght@400;600;800;900&family=JetBrains+Mono:wght@400;500`
- Display: Archivo 900, letter-spacing −0.035em, line-height 0.9. Title slide 180–210px; section/content titles 96–120px.
- Body: Archivo 400, 30–36px, muted color.
- Mono (labels, header, hashes, captions): JetBrains Mono 500, 18–24px.

**Tokens**
| Token | Light | Dark |
| --- | --- | --- |
| `--paper` | `#f3f2ee` | `#0b0c10` |
| `--ink` | `#121316` | `#eceef3` |
| `--muted` | `#6b6d73` | `#8a8f9c` |
| `--rule` | `rgba(18,19,22,.14)` | `rgba(236,238,243,.14)` |
| `--accent` | `#2445ff` | `#5a72ff` |
| `--accent-ink` (text on accent) | `#ffffff` | `#0b0c10` |

**Signature elements**
- Background: 120px square grid drawn with `--rule` lines.
- Headline ends with an accent-colored period: `Tokenized deposits<span class="accent">.</span>`
- Eyebrow label in mono, accent color, prefixed with `// `.
- Chained blocks: 170×96px boxes, 2px ink border, square corners, joined by 56px ink lines; only the final/active block is filled with accent.
- Cards: square corners (border-radius 0), 2px ink border or `--rule` hairline, no shadows.
- Tables: hairline rows, mono uppercase headers.

---

## 4. Theme: Editorial

**Personality:** an economics journal with a soft glow. Serif headlines with italic amber phrases, deep green ink, airy layouts.

**Fonts** (Google Fonts): `family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,800&family=Instrument+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400`
- Display: Fraunces 600, `font-variation-settings:'opsz' 144`, letter-spacing −0.02em, line-height 0.98. Title 110–130px; content titles 80–100px.
- Accent phrase inside headlines: Fraunces 400 *italic* in accent color (this counts as the slide's accent moment).
- Body: Instrument Sans 400, 30–34px, muted.
- Mono labels: IBM Plex Mono 400, 20–22px, uppercase, letter-spacing 0.12em.

**Tokens**
| Token | Light | Dark |
| --- | --- | --- |
| `--paper` | `#f2ece0` | `#0f2621` |
| `--ink` | `#13302a` | `#f1e9da` |
| `--muted` | `#5d6b63` | `#9fb1a7` |
| `--rule` | `rgba(19,48,42,.18)` | `rgba(241,233,218,.16)` |
| `--accent` | `#d9931c` | `#f0ad3a` |
| `--panel` | `#e8dfcd` | `#163530` |

**Signature elements**
- Background: soft radial accent glow (~14% accent) at the right side over `--paper`.
- Header: thin `--rule` underline beneath the header row; course name set in italic serif on the title slide.
- Network diagrams: circular nodes (2px ink outline, paper fill) joined by dashed ink lines (`stroke-dasharray: 6 8`); one node filled with accent.
- Cards: `--panel` fill, 2px radius at most, no borders or a single `--rule` hairline.
- Pull quotes: large Fraunces italic, with a thin accent rule on the left.

---

## 5. Theme: Terminal

**Personality:** a block explorer turned poster. Wide uppercase display type, mono everything else, a single lime highlighter.

**Fonts** (Google Fonts): `family=Unbounded:wght@500;700;800&family=IBM+Plex+Mono:wght@400;500;600`
- Display: Unbounded 800, uppercase, letter-spacing −0.03em, line-height 1.02. Title ~120px; content titles 72–90px. Unbounded is very wide: keep titles to 2–3 short words per line and check for overflow.
- Body and labels: IBM Plex Mono 400/500, body 28–30px, line-height 1.5.

**Tokens**
| Token | Light | Dark |
| --- | --- | --- |
| `--paper` | `#e9ebe4` | `#0c0d0b` |
| `--ink` | `#0e0f0c` | `#eef1e6` |
| `--muted` | `#5e6158` | `#878b7e` |
| `--rule` | `rgba(14,15,12,.16)` | `rgba(238,241,230,.14)` |
| `--accent` | `#b6e400` | `#c8ff1a` |
| `--cell` | `#d7dacf` | `#1a1c17` |
| `--on-accent` (text on accent) | `#0e0f0c` | `#0c0d0b` |

**Signature elements**
- Top status bar: full-width, 84px, 2px ink bottom border; small square status dot in accent (the one allowed continuous blink).
- Command-style eyebrow: `> query --topic <slug>` in mono, muted with the verb in ink.
- Highlighter: one headline word wrapped in `<mark>` with accent background and `--on-accent` text.
- Block grid: 6-column grid of 82px square cells in `--cell`, a few filled with ink, a few with accent.
- Footer: 2px ink top border with three mono fields (presenter · date · hash) on the title slide; on content slides use only the header chrome.
- Cards: square corners, 2px ink border; the highlighted card gets an accent top bar, not an accent fill.

---

## 6. Theme: Index

**Personality:** a Swiss-style studio pitch document. Huge neutral grotesk type, numbered sections, hairline rules, tiny bracketed labels, and one hot orange. Inspired by the "Noteform" pitch template in `inspiration/noteform-pitch/` (our own version: never copy its name, copy or photos).

**Fonts** (Google Fonts): `family=Hanken+Grotesk:wght@400;500;600;700`. Display 500, tracking −0.035 to −0.055em; section titles and big words in UPPERCASE; body 500, 19–30px; labels 600, 17px, uppercase, written as `↓ (LABEL)`.

**Tokens**
| Token | Light | Dark |
| --- | --- | --- |
| `--paper` | `#fbfaf8` | `#1c1c1e` |
| `--ink` | `#1c1c1e` | `#f1ede7` |
| `--muted` | `#8e8b86` | `#75726e` |
| `--accent` | `#ff4b2b` | `#ff5536` |
| `--on-accent` | `#f4efe8` | `#f4efe8` |
| `--panel` | `#ebe7e1` (warm cream) | `#262628` |

**Signature elements** (all in `components/layouts.css`, usable in any theme):
- Slides alternate panel colors: `bg-paper`, `bg-panel` (cream), `bg-ink` (near-black), `bg-accent` (orange, used for section openers only).
- Section header `lx-head`: hairline on top, muted section number ("4.5") in a 340px left column, UPPERCASE title.
- `lx-giant`: one enormous word or number (cover title, section number "1").
- `lx-rank`: ranked rows (number, BIG WORD, solid bar); the highlighted row's bar is the accent.
- `lx-stats`: big-number grid with small bold label and muted caption.
- `lx-steps`: process rows (1 ISSUE / 2 TRANSFER / 3 REDEEM) with a short description column.
- `lx-quote` + `lx-quote-by`: big UPPERCASE statement with a muted second half.
- Photos: rounded corners (6px), placed in the right column; label above them with `lx-label`.
- Accent rule still applies: the orange appears once per slide (or as the whole background of a section opener).

Reference deck: `brand/themes/index.html`.

## 6b. Theme: Slate

**Personality:** muted slate + warm greige, organic blob shapes, photos inside arches and circles, airy letter-spaced capitals. Remade from the "Prezfull" template (`inspiration/templates/slate-organic-prezfull.webp`).
**Fonts:** `family=Josefin+Sans:wght@300;400;600&family=Mulish:wght@400;500;600` (+ Noto Sans TC). Titles Josefin Sans 400, UPPERCASE, tracking 0.06em; body Mulish.
**Tokens:** light paper `#e2dbd0`, mid `#cbc2b4` (`tone-mid`), ink `#2b2b2e`, accent/dark slate `#44474d`; dark paper `#3e4146`, ink `#ece6dc`. Alternate `tone-dark` / `tone-mid` slides like the original.
**Signature layouts (reference deck `brand/themes/slate.html`, 12 slides, faithful to the template):** dark photo cover with organic corner shapes and centred title + outline button; Who we are (light/dark split with pill photo); Problem/Solution (two circle photos on a diagonal); Market (dark numbered tabs with arrow + bar chart + donuts); Mission (circle photo over a dark wave); Meet the team (4 cards); Phone mockup with progress bars; Timeline of circles; Cycle diagram; Business model 01/02/03 over a photo band; Image gallery; three arches + Thank you. Images are `.ph-slot` placeholders: replace with `<img class="ph …">`.

## 6c. Theme: Heritage

**Personality:** aged parchment, dark-brown alternate slides, classical engraved capitals, double-rule frames, sepia photos, a row of line icons like museum artefacts. Remade from the "Mexico Archaeology Initiative" deck (`inspiration/templates/heritage-archaeology.webp`).
**Fonts:** `family=Cinzel:wght@500;600;700&family=EB+Garamond:ital,wght@0,400;0,500;1,400` (+ Noto Serif TC). Titles Cinzel 600 UPPERCASE; body EB Garamond.
**Tokens:** light parchment `#ecdfc5`, ink `#3a281b`, panel `#e0cfae`, accent `#a5804b`; dark brown `#3b2a1f`, ink `#f1e4cb`, accent `#c9a26a`. `tone-dark` gives the dark-brown slides.
**Signature:** **Signature layouts (reference deck `brand/themes/heritage.html`, 11 slides, faithful to the template):** framed cover (title, double rule, bullet subtitle, wide sepia photo, artefact icon row, double-ruled footer band); Contents (photo + 01–05 badge rows); Introduction (dark, photo + two columns); Leadership team (6 portrait cards); The Challenge (icon cards + 60% AT RISK box); Our Solution (dark photo grid); How it works (4 icon columns); Competitive landscape (dark 2×2 matrix); Measurable impact (stat circles over photo); Execution roadmap (4 arched photos); Partnership inquiries. Small running header on every content slide. Photos get `filter: sepia(.4)` or `.ph-bg.is-sepia`.

## 7. Font pairings (English + 繁體)

`brand/fonts.css` defines 14 pairings that sit on top of any theme: `<html data-theme="index" data-font="garamond">`. Each pairing stacks an English font with a matching Traditional Chinese font, so mixed 中英 text renders consistently. Load the pairing's Google Fonts link from `brand/fonts.json`. Visual specimen: `brand/fonts.html`.

| `data-font` | Feel | English display / body | 繁體 |
| --- | --- | --- | --- |
| `garamond` | Law & academia | Cormorant Garamond / EB Garamond | Noto Serif TC |
| `caslon` | Legal document | Libre Caslon Text | Noto Serif TC |
| `cactus` | Classical 繁體 | Cactus Classical Serif / EB Garamond | Cactus Classical Serif |
| `bodoni` | Renaissance editorial | Bodoni Moda / Cormorant Garamond | Noto Serif TC |
| `playfair` | Classic magazine | Playfair Display / Source Sans 3 | Noto Serif TC + Noto Sans TC |
| `instrument` | Modern elegant | Instrument Serif / Instrument Sans | Chiron Sung HK |
| `poster` | Condensed poster | Bebas Neue / Barlow | Noto Sans TC |
| `sora` | Clean tech | Sora / Manrope | Noto Sans TC |
| `bricolage` | Friendly grotesk | Bricolage Grotesque | Chiron Hei HK |
| `syne` | Art-school expressive | Syne / DM Sans | Noto Sans TC |
| `wenkai` | Literary handwritten | LXGW WenKai TC (霞鶩文楷) | same |
| `rounded` | Warm & friendly | Nunito | Huninn (粉圓) |
| `notes` | Casual notes | Caveat / DM Sans | Iansui (芫荽) |
| `mono` | Typewriter / code | Space Mono | LXGW WenKai Mono TC |

Rules: one pairing per deck; for Chinese text set `lang="zh-Hant"` so tracking and uppercase relax automatically. The four themes also fall back to Noto Sans/Serif TC for Chinese even without a pairing.

## 8. Logo and icons

- The user has no logo. Do not invent one, and do not use the NTU crest or any institution's logo. Course names may appear as text only.
- Icons: simple line icons drawn as inline SVG, 2px stroke in `--ink`, square or round caps to match the theme (Ledger/Terminal square, Editorial round). No emoji as icons, no icon fonts.
