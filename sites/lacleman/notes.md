# Lacleman website: notes

Started 2026-12-01 (moved over from an earlier brainstorm with Codex). Status: **brainstorm**, no drafts yet.

## Goal
Company website for **Lacleman**, a Singapore start-up quant trading firm with two businesses:
1. **Compute Index**: research and data on the compute (GPU / AI compute) market: supply and demand, regions/sources, index trend.
2. **Options quant trading**: options trading business and research methods.

## Audience
- Potential clients and partners: understand the business, research ability and professionalism quickly.
- Finance and tech industry people: see how Lacleman applies quant methods to the compute market and to options.
- Potential hires: feel the technical depth, research culture and direction.

## Content (from the brief)
- Company intro: who Lacleman is, how it researches markets with quant methods, how the two businesses fit.
- Compute Index: supply/demand, region or source comparison, index trend. Bar, pie, line charts, map.
- Options quant trading: business and method. Candlestick (K-line) chart, price paths, volatility, other market data visuals.
- Research + contact: research method or articles (if there is real content), contact, partnerships, careers.

## Look and motion (from the brief)
- Mathematical, research feel: formulas, equations, handwritten math annotations.
- Charts everywhere data appears: bar, pie, curves, line, candlestick.
- Moderate animation: charts and data draw in as you scroll.
- Smooth, buffered scrolling like the Numa template.

## Codex's suggestion (carried over)
- Theme line: **"how quant research turns into market insight."**
- Each business gets its own visual language under one brand:
  - Compute Index = macro data research: map, capacity comparison, rankings, trend charts.
  - Options = market dynamics: candlesticks, price curves, volatility visuals.
- Formulas and handwritten notes are atmosphere; headings, business copy and numbers stay plain and readable.
- Motion for data changes and page rhythm; smooth scroll that never gets in the way of reading.

## References
Two Sigma (twosigma.com), Optiver (optiver.com/what-we-do/trading), compute.world, Numa template (shop.coreconcepts.design/product/numa). Logged in `inspiration/README.md` #12–15.
These sites are blocked by the cloud network, so Claude has not seen them. **Need screenshots from the user** of the parts they like.
Numa is a paid template: we rebuild the *scroll feel* (smooth scroll + scroll-drawn charts), not its look.

## Claude's first ideas (2026-12-01, not yet agreed)
Page outline (one long page, sections can split into pages later):
1. Hero: one line of the theme + a chart that draws itself while a formula writes in by hand next to it.
2. What we do: the two businesses side by side, each a door into its section.
3. Compute Index: world map with regional capacity → supply vs demand bars → index line that draws on scroll → ranking.
4. Options: candlestick chart → volatility smile/surface curve → Greeks/pricing formula with handwritten notes.
5. How we research: 3–4 steps (data → model → test → execute), each with a small formula.
6. Research notes / articles (only if real content exists).
7. Careers + contact.

Two look directions to choose from:
- **A. Research notebook**: warm paper-white background, serif headings, monospace numbers, handwritten annotations in one "red pen" accent. Calm, academic, unusual for a trading firm.
- **B. Trading floor at night**: near-black background, crisp grotesk type, chart lines in two accent colours (one per business), formulas as faint chalk-like notes. Closer to Two Sigma / Optiver.
- (Possible mix: dark hero + Options section, light Compute + research sections.)

Tech idea: plain HTML/CSS/JS, smooth scroll (Lenis), scroll animation (GSAP ScrollTrigger), charts as hand-made SVG or D3; candlesticks possibly via TradingView Lightweight Charts (open source, needs attribution).
Compliance note: a MAS-regulated trading context: avoid return/performance claims, add a disclaimer, label sample data as illustrative.

## Open questions
- Does Lacleman already have a logo, colours, fonts, domain? (Slide-studio brand is the user's own; the company site probably needs Lacleman's identity.)
- Language: English only, or English + 繁體中文?
- Data: real Compute Index / options data available, or illustrative sample data for now?
- One long page or several pages?
- Look direction A, B or mix?
- Where it lives: its own **private** repo (recommended, company work) vs this public repo.
- Screenshots of the references.

## Decisions (2026-12-02)
- **No tagline / one-line slogan.** The earlier "how quant research turns into market insight" line is dropped.
- **Language: English only.**
- **Data: illustrative sample data**, always labelled "illustrative".
- **Look: white background, professional.** Direction A/B no longer open: start from white and keep it serious. (Dark sections only if the user later asks.)
- **Domain:** lacleman.co is bought. Not live yet: first a private demo, go live only after everything is confirmed.
- **Order of work: look first, content later.**
- **Where it lives:** private repo `chris910425/lacleman-site` (created by the user 2026-12-02). First design is on its branch `design/first-pass`; its own `NOTES.md` holds the design decisions, placeholders and open items. Keep the site's work and notes there, not in this public repo.
- "1" repo keeps its name (user said do not rename).

## Lacleman brand, measured from the user's slide PDF (Project 2 deck, Sep 2026)
Logo = wordmark "LΛCLEMAN": all caps, light serif, the A is a bare chevron (no crossbar). Two blues inside the logo:
- **Logo blue `#1B61AC`** (main letters), **cyan `#00A2E9`** (the chevron).
- Slide title/rule blue `#1F5FA9` (same family as the logo blue).
- Ink (body text) `#23373B` (dark teal-grey), page ground `#FAFAFA`.
- Slides use a thin blue hairline under the header, Computer-Modern-style maths, schematic charts labelled "illustrative", and a viridis-purple surface plot.
How it was measured: the PDF holds the logo as an embedded image with a transparency mask (1368×252 px). Extract it with `pdfimages -png`, keep only fully opaque pixels, count the colours. Better source for the real site: ask the user for the logo as SVG.

