# SMARTIAN part 1 (SC6108 team presentation)

- **Goal:** the user's part of a 30-min team talk on Choi et al. 2021 (SMARTIAN, ASE 2021), then 10–15+ min of hard Q&A.
- **Scope:** §I to §III-A, about 10 min. Gao takes §III-B onwards (method); third teammate §V–VIII.
- **Audience:** classmates who know Ethereum basics, not fuzzing.
- **Language:** slides in English; chat with the user in 繁體中文.
- **Format:** PowerPoint (.pptx).
- **Speaker:** philosophy background, no programming. Short bullet notes only; no script allowed.
- **Style:** Raw Grid, original colours (user, 2026-12-28). Every box has the hard shadow. Few words on slides; detail lives in the speaker notes.
- **Status (2027-01-01):** draft 3 built from change list 2: cover + 12 slides + 9 hidden parts pages (see Draft 3b). `build.py` reads titles and notes from `smartian_part1_outline.md` (slide numbers = page numbers). The file in this public repo has a placeholder instead of Table II on page 7; the user got the full file (`build.py --table2 <crop of PDF p.3>`). Rebuilding overwrites hand edits: once anyone edits the .pptx, change the .pptx directly.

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

## Change list
Done 2026-12-28 (draft 2, now the main deck: cover + 11 slides + 8 hidden parts pages):
1. Cover: SMARTIAN, subtitle, names in the user's order (Chang Chun-Wei, Gao JianLin, Liu XinYu).
2. Fewer boxes. Rule: only a transaction (f, g, h) is a box with a shadow; everything else is type, lines, dots or a colour field. User saw trials of slides 1 and 5, then asked for the rest.
3. "found in seconds" fits on one line.
4. Speaker notes no longer point to "boxes" or old slide numbers (page number = outline order + cover).
The user is still adding suggestions.

ROUND 1 (before): design 6, clarity 7, idea 6, content 8, overall 6.5. 74 shadowed boxes on 11 slides.
ROUND 2 (after): layout words: cover, big number, loop, lanes, cards+list, columns, table, number+list, step lines, code split, two rows, bars+field. No repeats in a row. 12 shadowed boxes, all transactions.

## Change list 2 (ALL BUILT 2027-01-01 in draft 3; kept as a record; numbers = page numbers of draft 2; draft pictures and the separate slide scripts are in the git history)
1. Page 10 (Fig 1 code): go back to the original draft 1 style: code in a white box with the hard shadow, not the black half page. The old version is `fig1()` in `build.py` at commit 6218a48.
2. Page 2 (The DAO): stress $70M as well as 3.6M. 3.6M is a bit too big now; shrink it so both big numbers fit. Bottom-left text must change, since it currently says "worth $70M in 2016".
   Layout confirmed by the user (reentrancy bottom-left): two equal numbers side by side, about 150 pt (now 290), split by the vertical line. Small label under each: "ether stolen" / "value in 2016". Bottom-left becomes "reentrancy / called again midway" (same words as page 8); bottom-right "no patch" stays.
3. Page 1 (cover): make the subtitle smaller so it fits on one line (now 28 pt; about 21-22 pt should fit, check with some room to spare for Segoe UI). Close the gap it leaves under SMARTIAN.
4. Page 8 (13 bugs): stop stressing four of them. Show the paper's own Table I, only ID + full name, all 13 equal, in our style.
   Claude's layout proposal (not confirmed): keep the green area with the big 13 on the left. Right: two columns (7 + 6) with thin black rules, no frame; ID in heavy type, name in regular type, about 20 pt, the paper's alphabetical ID order. "* optional" for FE and RV stays in the source line.
   Names checked against Table I (p.2): AF Assertion failure, AW Arbitrary write, BD Block state dependency, CH Control-flow hijack, EL Ether leak, FE Freezing ether*, IB Integer bug, ME Mishandled exception, MS Multiple send, RE Reentrancy, RV Requirement violation*, SC Suicidal contract, TO Transaction origin use (the paper misprints "Tranasaction"; our draft said "tx.origin use").
   Follow-up when building: speaker notes and outline slide 5 still explain RE/IB/ME/BD one by one; keep only the RE = The DAO line in the notes and move the others to Q&A backup. "called again midway" then appears only on page 2.
5. NEW page between page 2 (The DAO) and page 3 (fuzzer loop). Only big words, two lines: "What is fuzzing" / "and why it matters" (user's exact wording, with "and"). Not two left-aligned lines: line 2 starts below the middle of line 1, stepping down to the right (staircase).
   Staircase confirmed by the user. Details from Claude: white page, no title bar, no box; both lines same size and weight, about 64 pt (the most that fits on one line each when line 2 starts at the middle of line 1); line 1 at the left margin, line 2 ends near the right margin. Speaker note: one line on why it matters (it finds bugs automatically before deployment, linking back to page 2).
   Page numbers in this list are the CURRENT ones; after this page is added, page 3 and later move down by one.
6. NEW page right after item 5: definition of fuzzing, designed with the library's quote element (`lx-quote` + `lx-quote-by`: big statement, part of it muted, source line at the bottom). Raw Grid has no quote part yet: add one to `rawgrid_pptx.py` and to the hidden parts pages when building.
   CONFIRMED by the user (plain version on the slide): "Fuzzing refers to a process of repeatedly running a program with generated inputs ..." with "repeatedly running a program with generated inputs" in black and the lead-in in grey. Source: Manès et al., "The Art, Science, and Engineering of Fuzzing: A Survey", IEEE TSE 2019 = reference [45] in the SMARTIAN paper; Sang Kil Cha co-wrote both. [not in the SMARTIAN paper, which does not define fuzzing]
   Wording seen only through a web search summary; the original PDF is blocked from this workspace. CHECK word for word before the slide goes out: https://softsec.kaist.ac.kr/~sangkilc/papers/manes-tse19.pdf (abstract). arXiv v4 has a different definition.
   Then drop the first speaker note on the loop page (same definition).
   User found an official talk: LINE Developers on YouTube, "SMARTIAN: Enhancing Smart Contract Fuzzing with Data-Flow Analyses - 2021 English version -" (36:09; definitions slide at 10:27, chapter "Fuzzing techniques"). LINE Plus is one of the paper's affiliations. Its slide says:
   - Fuzz: "generating a stream of random characters to be consumed by a target program"; term from Miller et al., 1990.
   - Fuzzing: "the execution of the PUT (Program Under Test) using input(s) sampled from an input space (the "fuzz input space") that protrudes the expected input space of the PUT." Same formal definition as Manès et al. (arXiv version).
   - Fuzzer: "a program that performs fuzz testing on a PUT". Fuzz testing: "the use of fuzzing to test if a PUT violates a security policy".
   Decided: keep the plain Manès sentence on the slide; put the formal definition and Fuzz/Fuzzing/Fuzzer in the speaker notes and Q&A backup.
7. Problem statement: the user noticed the deck never says plainly why the authors built SMARTIAN. True: page 6 shows only the three requirements (the positive side), and the main problem (transaction order) first appears on pages 9-12.
   Paper §I (p.1): "all the existing tools we found suffer from one or more of the following issues": (1) no replayable test cases / incomplete output, so coverage is hard to compare; (2) tool or data often not public; (3) few bug classes. Then "a critical technical challenge in current fuzzers in handling stateful transactions": random order [31],[53],[70] or machine learning [35], "none of the approaches is deterministic".
   CONFIRMED by the user: no extra page; turn page 6 into the problem statement. Title suggested, not confirmed: "Existing tools fall short in four ways". Three open columns: "Hard to replay" / "Not always public" / "Too few bug types"; below, a pink strip across the page: "Can miss the right transaction order" as the main one. The three requirements move to the speaker notes; the table on page 7 still shows them as columns.
   The LINE talk uses the same split (user's screenshots): "Many Bug-Finding Tools Suffer from Issues" (3 items), then "One More Critical Technical Challenge" (coverage is not enough; persistent state; current fuzzers use random order or machine learning). Use it for speaker notes: issues on page 6; persistent state on page 9; coverage and random/ML on page 11.
   Follow the PAPER where the talk is looser: talk "doesn't report where the bug is triggered" = paper "do not produce replayable test cases"; talk "not open-sourced" = paper "do not always provide" tool or data; talk "all fails in detecting" = paper "prone to potential failure".
8. Scope check: the user asked whether their part must explain how SMARTIAN works. No: that is §III-B onward (Gao). User's part says what SMARTIAN is in one sentence and hands over. No new page, no contributions list (user's earlier decision stands).
   Speaker notes to add when building: page 8, "SMARTIAN is the authors' own grey-box fuzzer for smart contracts" (grey-box = it sees some of what happens inside, such as which code ran); page 12, Generate -> static analysis before fuzzing, Recognise -> data-flow feedback during fuzzing.
9. Page 3 (fuzzer loop), user's list, record as given:
   - Mutate -> Execute arrow: label "test case".
   - Under "Bug?": small "bug oracle" (Gao will use the term).
   - Under "New code?": small "coverage" (used later for S_A and S_B).
   - Centre text "one hour" -> "repeat for one hour".
   - Pink circle: label "picked" (or explain it aloud). Claude: use the label; it sits where the arrow to Mutate starts.
   Speaker note: one hour is the paper's budget per contract, not a rule of fuzzing. Wording across the deck: a test case is what gets run; a seed is one that was kept.
10. Page 4 (toy bug, four runs), CONFIRMED by the user:
   - Title -> "Keeping 151 leads to the bug" (the user asked what the page was for, so the point must be in the title).
   - 151 line in pink, label "new code, keep" (matches "New code?" on page 3). Keep one pink emphasis: the bug dot then goes black or white.
   - Small label "input" above the numbers on the left.
   Change the title in the outline (slide 2b) too, since build.py reads it from there.
11. Page 4 (toy bug): the user asks whether it can go, explaining on page 3 only. DECIDED: delete it (no hidden copy, so item 10 is dropped; the old page is in build.py at commit f9dabe9). REMIND the user about it when the new deck is delivered: they will rehearse and see whether they get stuck on this point; if so, bring it back with the item 10 changes. Saves about a minute, which the two new fuzzing pages use up.
    When building: page 3 notes get the 151 -> 152 example in two spoken lines ("151 is not the bug, but it reaches new code, so it is kept; one small change gives 152, the bug"). Page 5 note "In the toy example the input was one number" and page 11 notes must point to page 3's "New code?" instead.
12. Storage and transaction sequences: the user feels the deck never says that this is what makes fuzzing hard. The parts are there (page 5 sequence, page 9 storage, page 11 coverage) but no page states the cause. Paper abstract: "a sequence of transactions shares persistent states. Unfortunately, such a characteristic makes it difficult for existing fuzzers to find out critical transaction sequences."
    ON HOLD (user): not sure page 9 is in the right place, and finds its step-line picture not very necessary. They have not read that part of the paper yet and will come back to it. Do NOT change page 9 until then; ask about it before building.
    Ideas to bring back: (a) move it right after page 5, so sequence -> storage -> why order matters run together; (b) drop the picture and say it on page 5 or page 10, where f writes stateA and g reads it.
    Earlier proposal, also on hold: no new page. Page 9 title -> "Storage makes transaction order matter"; label the line "balance in storage". Speaker notes page 9: storage persists -> order changes the result -> the fuzzer must find the order too. Page 11: and coverage cannot see it.
13. NEW content for the "A contract is tested with a list of transactions" slide (page 5), given by the user 2026-12-29. Picture approved, WAITING for the go to build: `draft-order-slide.png`; code ready in `order_slide.py` (`order_slide(prs)`), speaker notes included word for word.
    - Title "Same transactions, different order, different result". Row A ends at 0, row B at 12. Changed by the user after the first picture: BALANCES are the boxes (three per row), deposit / withdraw sit on the arrows between them, so it reads as a sequence. Kept: the pink area on the right with the big final balances. Balances use the storage-slot card (green name strip), so on later pages plain boxes = transactions (f, g, h) and green-strip cards = stored values. Second picture APPROVED by the user as final.
    - Position: right after the 13 bug classes, right before Fig 1. It therefore takes the place of page 9 (same 10 / +2 / -12 example), so page 9 goes and item 12 is settled by this slide.
    - Do not show f, g or h on any slide before Fig 1. Checked: page 5 was the only one.
    - Removed with page 5: who sends a transaction, arguments. Fig 1's speaker notes must explain msg.sender / the deployer (they already do).
    - Update the outline to match (slide 2c out, slide 6 replaced) when building.
    Order after all changes: cover, The DAO, What is fuzzing, definition, loop, problem statement, table, 13 bugs, THIS, Fig 1, S_A / S_B, closing = 12 pages.
14. Problem statement page (new page 6), user's wording and icons 2026-12-30. Draws on item 7; code ready in `problem_slide.py`, picture `draft-problem-slide.png`, WAITING for the go.
    - Big words stay Replayable / Public / Broad; subtitles as questions, exactly: "Can anyone reproduce the bug?", "Can anyone get the tool and data?", "Can it find many kinds of bugs?"
    - Icons: Public keeps the globe. Replayable = play triangle inside a circular arrow (like YouTube replay). Broad: A lens (chosen) with three shapes (Claude's pick, in the draft), B one dot fanning out to four shapes, C four different bugs (`draft-broad-icons.png`).
    - DECIDED by the user: Broad = icon A. Order is NOT on this page: the paper lists three issues and raises order separately, so the pink strip is dropped and order first comes up on page 9 (its first speaker note already makes that link). This overrides the strip in item 7.
    - Title therefore "Existing tools fall short in three ways", which also matches page 7, "None of the seven earlier fuzzers does all three".
    - When building: add the chosen icons to the kit and the hidden icon page.
15. Page 7 (table): the user noticed it does not show all tools. Table II has 24 rows (23 earlier tools + SMARTIAN): 9 static analyzers, 7 symbolic executors, 8 fuzzers. Our slide had 6, only 3 of them earlier fuzzers, while the title talks about seven.
    Claude's proposal (not confirmed): show all seven earlier fuzzers + SMARTIAN, drop the Kind column and the two symbolic executors. Picture `draft-fuzzer-table.png`, code `fuzzer_table.py`. Counts read off Table II (p.3): ContractFuzzer 5, ContraMaster 3, Echidna 1, Harvey 7, ILF 7, Reguard 1, sFuzz 6, SMARTIAN 13. "?" = tool not public, authors could not tell.
    Speaker notes when building: add "the paper compares 23 earlier tools; here are the seven fuzzers"; keep the Manticore point as Q&A backup (symbolic executor, passes the first three columns, 9 of 13).
    Checked by the user's screenshot: the .pptx opens correctly in real PowerPoint with Segoe UI Black (page 7).
16. CANDIDATE for page 7, not decided: the user asked to SEE a bar chart before choosing (against item 15's seven-fuzzer table). Picture `draft-bar-chart.png`, code `bar_slide.py`. Title "Each of the 23 existing tools falls short somewhere"; bars out of 23: public tool 18, public data 7, replayable 3, all 13 bug kinds 0 ("0, the most is 11"). All counts recomputed from Table II and correct; Manticore 9 and Echidna 1 too.
    Also wanted with it: a backup page at the very end with the full Table II cropped from PDF p.3 (crop not stored here, public repo).
    Q&A: "replayable 3" counts full ticks only; 2 more are partial (Mythril, teEther) and 3 unknown (sCompile, Harvey, Reguard). The 0 is partly built in: the 13 kinds are the authors' own list, and SMARTIAN was built to cover it.
    Claude's advice: take the bar chart. If taken, item 15 is dropped.
17. Page 7 bar chart, version 2 (user's text, replaces item 16's layout; picture `draft-bar-chart.png`, code `bar_slide.py`; waiting for the user's OK). Title "Few existing tools meet each requirement". Same order as page 6, same colour: Replayable 3, Public (shares its test data) 7, Broad (more than half of 13 = 7 or more) 7, out of 23. No text block at the bottom. Recounted from Table II: correct.
    Broad 7+ = Mythril 11, Securify 10, Slither 10, Manticore 9, Remix 7, Harvey 7, ILF 7.
    Q&A, important: Manticore is in all three bars. Answer: it is a symbolic executor, not a fuzzer, and covers 9 of 13; the paper's claim is that no current FUZZER meets all three (§I).
    "More than half" is OUR cut-off, not the paper's. Public counts shared data only; tool AND data both public = 6 (Zeus shares data but not the tool).
    Table II backup page at the very end still wanted.
18. Page 7 bar chart, final layout asked for by the user (picture `draft-bar-chart.png` APPROVED as final, code `bar_slide.py`; replaces items 15, 16 and 17's layouts, the Q&A points there still hold; footer stays as the user wrote it): small labels and "23 tools" removed. Original colours: black = filled, light grey = empty. After the big 3 / 7 / 7 comes a small " out of 23", also black. No 23 at the right end.
    Tried and rejected on the way: outline-only 23, mid-grey 23, other greys, same-colour 23 with a shadow, pink and green bars.
    With the labels gone, what each bar counts must be SAID: Replayable = gives the exact steps to rerun; Public = shares its test data; Broad = 7 or more of the 13 bug kinds (our cut-off). Put these first in the speaker notes. Claude suggested adding the Broad cut-off to the footer; not answered yet.

Working rule from the user (2027-01-01): when they ask whether Claude has understood, FIRST say back what they mean and wait; do not act yet.

FINAL so far (new page numbers): 6 problem statement (content and icons decided, picture not formally approved), 7 bar chart, 9 order slide. Backup page at the very end: full Table II.

## After draft 3
- Page 4 quote checked against the original PDF: word for word.
- Small choices made while building: big numbers on page 2 at 126 pt (150 did not fit), lead-in of the quote in dark grey so a projector shows it.
- REHEARSAL REMINDER (item 11): does the user get stuck at 151 -> 152 on page 5? If so, bring the toy-example page back (commit f9dabe9 + item 10).

## Draft 3b (user, 2027-01-01)
- Table II moved from the backup page to a new page 7, right before the bar chart (now page 8). Deck = 13 pages + 9 hidden parts pages, no backup page. Page numbers after 6 are one higher than in the lists above.
- Page 3: stairs and dots tried, rejected by the user. Back to black on white, only the word fuzzing is green. Our green alone is invisible as text on white, so the word has a black outline and hard shadow (kit: `pop`). LibreOffice does not draw that effect; check it in PowerPoint.
- Page 4: quote marks in two corners and broken corner lines, after a picture the user sent; redrawn in Raw Grid (pink, black border, hard shadow). Kit: `quote_marks`, `quote`.
- The public copy has a placeholder on page 7 instead of the table.
- Page 6: the three icons are centred in their columns (user); words stay left-aligned.

## Change list 3 (recorded, NOT built yet; wait for the user's go)
1. Page 6 title -> "A practical testing tool should meet three requirements" (user's exact words, 2027-01-02). The user says they already changed it, so their own copy of the .pptx may be hand-edited: before the next build, ask for their file and edit that one, or a rebuild will overwrite their changes.
   When building: also change the title in the outline (slide 6). The speaker notes of page 6 still open with "existing tools ... each has at least one" problem; start with the three requirements instead and leave the shortfall to pages 7 and 8.
2. Page 11 (Fig 1 code): mark the whole brace that holds bug in a more striking colour from our palette (user, 2027-01-02). Claude reads this as `{ bug(); }` on line 20, braces included. The line already has the light pink marker, so Claude proposes the inverse: black block, pink bold letters, only there; the other marked lines stay light pink. NOT confirmed: the part meant (`{ bug(); }` or all of h(), lines 19-21) and the colour.
   Picture shown to the user, waiting for the decision: `draft-page-11-bug.png` (only `{ bug(); }` black with pink letters). In build.py: split line 20 at `{ bug(); }`, text colour pink, highlight 0A0A0A.
3. Page 12 redone to the user's spec (2027-01-02). Code `slide12_new.py` (title, texts, notes word for word, click animation), pictures `draft-page-12.png` and `draft-page-12-clicks.png`; WAITING for the user's OK. Rule on this page: all boxes white, pink only for the curved arrow g -> h. Footer deleted; the source stays in the notes.
   Claude's choices: the pink arrow has a black border and hard shadow, because our pink is too pale alone on white. Kit: `swoop`, `animate`.
   When building: update the outline (slide 12 title, notes); page 13 "Three fuzzers ran for an hour each and missed it" follows from the last note. Dropped from the old notes: machine learning (ILF) and "prone to potential failure"; move to Q&A.
