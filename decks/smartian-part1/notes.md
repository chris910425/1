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
