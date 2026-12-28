# SMARTIAN part 1 (SC6108 team presentation)

- **Goal:** the user's part of a 30-min team talk on Choi et al. 2021 (SMARTIAN, ASE 2021), then 10–15+ min of hard Q&A.
- **Scope:** §I to §III-A, about 10 min. Gao takes §III-B onwards (method); third teammate §V–VIII.
- **Audience:** classmates who know Ethereum basics, not fuzzing.
- **Language:** slides in English; chat with the user in 繁體中文.
- **Format:** PowerPoint (.pptx).
- **Speaker:** philosophy background, no programming. Short bullet notes only; no script allowed.
- **Style:** Raw Grid, original colours (user, 2026-12-28). Every box has the hard shadow. Few words on slides; detail lives in the speaker notes.
- **Status:** draft 1 of the deck: `smartian-part1.pptx`, built by `build.py` from `smartian_part1_outline.md` (titles and notes are read from it). 11 slides + 7 hidden parts pages for teammates. Rebuilding overwrites hand edits: once anyone edits the .pptx, change the .pptx directly.

## Decisions
- Slide order fixed by the user. Q&A stays as notes, no slide.
- Fig 1 keeps the paper's line numbers so Gao can reuse it.
- Draft claims corrected against the PDF (table at the top of the outline).
- 2026-12-28: no contributions list. Slides 3 and 4 stay separate; 10-min timing reworked without merging.
- Titles: all 11 rewritten as plain facts, no slogans. Awaiting the user's OK.
- Before slide text is final, do an editing pass with the `humanizer` skill, titles first.
- From the NTU info-session deck: plain titles, no slogans, no small grey English corner labels.

## Style discussion (settled: Raw Grid original)
- Library + chart proposals shown on one private page (https://claude.ai/artifact/AM9CoztUp7LkhAma3wEtFk).
- Idea to discuss: f, g, h are always the same three cards (2c, 7, 8), so the audience sees order change.
- Chart rule to discuss: accent fill = "the thing to look at" only; same meaning on every slide.

## Open questions
- Do Gao and the third speaker use the same template?
- Is PropertyGPT's prover based on symbolic execution? Unverified.
- Team to agree on test case / seed / sequence wording (paper uses them interchangeably).
- This repo is public on GitHub, so this folder is readable by anyone.

## Change list (user is still adding; DO NOT build until they say go)
1. Add a cover: "SMARTIAN" very large; small line "Enhancing Smart Contract Fuzzing with Static and Dynamic Data-Flow Analyses"; an area for the three team members' names (names and order still needed).
2. Whole deck: reads as a pile of boxes, tiring to look at. Proposal below, awaiting the user's reaction.
3. Our own slip: slide 11 "found in seconds" now breaks onto two lines; widen that text box.

### Proposal for 2 (Claude, not approved)
- Rule: only a transaction (f, g, h) is a box with a shadow. Everything else becomes type, lines, circles or a full colour field.
- 1 full pink page, one giant number. 2a real ring with a pile of round seeds. 2b one forking path, four runs going deeper. 2c keep cards. 3 three words in open columns, no frames. 4 table with thin rules, dots for 13. 5 giant "13" + word list. 6 two step lines ending at 0 and 12. 7 code on a black half page + f, g, h. 8 keep cards, "same coverage" as plain text. 9 time lines, then the two needs in large type.

ROUND 1 (2026-12-28)
Seen in one second (cover / weakest slide): no cover; slide 7 (13 kinds) = a wall of 13 boxes
Idea (one sentence): f, g, h as the same cards, but hidden because everything else is a card too
Layout words: 1=boxes 2=flow 3=flow 4=flow 5=cards 6=table 7=grid 8=flow 9=split 10=flow 11=bars
Scores: design 6 · clarity 7 · idea 6 · content 8 → overall 6.5
Caps applied: three in a row with the same layout word (2, 3, 4): design ≤ 6.5
Top three problems:
1. 74 shadowed boxes on 11 slides; no slide is dominated by anything else. Fix: the rule above.
2. Every slide is white with the same header and mid-size objects. Fix: 2-3 full colour pages, bigger scale contrast.
3. Slide 7: 13 near-equal boxes. Fix: one giant "13" and a plain word list.

2026-12-28: user asked to see two slides first. Trial of slides 1 and 5 in `trial-slides-1-and-5.pptx` (`build_trial.py`); main deck unchanged. No boxes on either: full colour field, 290/250 pt number, 3px rules. Awaiting reaction.
