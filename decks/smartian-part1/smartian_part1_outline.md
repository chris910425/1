# SMARTIAN, Part 1: research motivation and problem formulation

Content skeleton only. No visual design has been chosen.

- **Paper:** Choi et al., "SMARTIAN: Enhancing Smart Contract Fuzzing with Static and Dynamic Data-Flow Analyses", ASE 2021
- **Covers:** §I to §III-A, ending at "…SMARTIAN was able to find the bug within just a few seconds." (PDF p.4, left column)
- **Next speaker:** Gao, from §III-B "Our Approach" (Fig 2)
- **Page numbers:** all are PDF page numbers
- **[not in paper]** marks examples, background and inference that the paper does not state

---

## Check against the PDF

Page references and table values were checked against the PDF. The Table II rows (tool columns and bug-class counts 9, 11, 1, 7, 6, 13) all match. These points did not match, or claimed more than the paper does. **Each fix is already made in the slides below.**

| # | Slide | Draft said | Paper says | Fix |
|---|---|---|---|---|
| 1 | 4 | Title: "Every existing tool misses at least one" | Table II (p.3) gives Manticore ✓ on replayable, public tool and public benchmark, with 9 bug classes. The paper's limited claim is about fuzzers only (p.1). | New title: "No existing fuzzer meets all three needs" |
| 2 | 7 | The bug needs "exactly [f(33), g(72), h()]" | "For example, one can trigger the bug with…" (p.4). Only the order is exact. Any x that leaves remainder 1 works, such as f(1) or f(65). | "for example [f(33), g(72), h()]" |
| 3 | 7 | Title: "existing fuzzers cannot crack" | Three fuzzers were run for one hour each: "none of the existing fuzzers *that we tested*" (p.4) | New title about order; the result stays on slide 9 |
| 4 | 8 | S_B "can never reach" the bug | The paper says argument mutation cannot trigger it. Swapping h and g in S_B gives S_A, so "never" is too strong. | "no change to the arguments can" |
| 5 | 2c | Three levels of mutation | §IV-C1 (p.6) has two: sequence level (insert, remove, swap) and transaction level (arguments, sender) | "Two levels, three things that change" |
| 6 | 2c | Run on "a local test chain" | Nethermind EVM is used for "deploying contracts and emulating transactions" (p.7) | "a local EVM emulator" |
| 7 | 2a | Feedback separates fuzzing from random testing | The paper calls ContractFuzzer a black-box fuzzer (p.11), so a fuzzer can lack coverage feedback | "coverage feedback separates grey-box fuzzing from blind random testing" |
| 8 | 4 | Echidna: assertion failure only | It "can only detect assertion failures and check custom properties" (p.1) | Custom properties added |
| 9 | 3 | Requirement 2 = public tool *and* benchmark | The numbered list says only "(2) publicly available" (p.1). Benchmarks come from the complaint just before it. | Kept, with a note. It matters for ILF: with benchmarks included, ILF fails (2). Without them, only (3) is arguable. |
| 10 | 1 | Code cannot be changed after deployment | The paper never says this | Marked [not in paper] |
| 11 | 6 | Deployer's address is saved at deployment | "*Typically*, the address of the deployer is saved" (p.2) | "typically" added |
| 12 | 5 | §II-B cited as p.2 | The merging of classes (BD, ME) is on p.3, left column | Source is now p.2–3 |

**Three more points**

- **Terminology:** the paper uses "transaction sequence", "test case" and "seed" interchangeably (p.4, footnote 1). Slide 2a separates them. Agree on this with Gao and the third speaker.
- **A tension in the paper itself:** p.1 says "all the existing tools we found suffer from one or more" of the three issues. Table II shows Manticore passing the first two, with 9 of 13 classes. A careful listener may notice.
- **The "about 900 s" timestamp figure** is not in the paper. A web search found that the main proof-of-work clients rejected blocks more than about 15 s in the future. Do not say 900 s unless you can cite a source.

---

## Timing

| Slide | 1 | 2a | 2b | 2c | 3 | 4 | 5 | 6 | 7 | 8 | 9 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Full version (min) | 1 | 1 | 1* | 1 | 1 | 1.5 | 1 | 1 | 1.5 | 1.5 | 0.5 | **12** |
| 10-minute version | 0.75 | 1 | 1 | 1 | 1.5 (3 and 4 together) | – | 0.5 | 0.75 | 1.5 | 1.5 | 0.5 | **10** |

\* The draft gave no time for 2b; 1 minute is an estimate.

**Cut in this order:**
1. Present slides 3 and 4 as one (saves 1 min).
2. Slide 5: say only the four highlighted classes (saves 0.5 min).
3. Slide 6: skip the balance example (saves 0.25 min).
4. Slide 1: one sentence on The DAO (saves 0.25 min).

**Do not cut 2b, 7 or 8.** Slide 8 is the core of the argument, and it depends on the other two.

---

# Act 1: Motivation

## Slide 1

**Title:** Smart contract bugs are expensive, and permanent

**On-slide content**
- The DAO, 2016: one reentrancy bug
- 3.6 million ether stolen, about USD 70 million at the time
- Deployed code cannot be edited [not in paper]
- So bugs must be found before deployment, by automated tools [not in paper: inference]

**Visual:** A simple timeline: write code → deploy → attack. Mark "deploy" as the point after which the code is fixed. Own diagram [not in paper].

**Speaker notes**
- The DAO: a shared investment fund run by a contract [not in paper]
- Reentrancy: the attacker re-enters the withdrawal before the first one is finished
- USD 70M is the paper's figure; other reports say 50M or 60M, depending on the ether price used [not in paper]
- Ordinary software gets a patch; a deployed contract does not [not in paper]
- So: test before deployment, and automate it

**Q&A backup**
- "Permanent" has exceptions: The DAO loss was reversed by a hard fork in July 2016, and some contracts use upgradeable proxies [not in paper]. If challenged: the exception needed the whole network to change its rules.

**Source:** §I, p.1 (The DAO figures)

**Time:** 1 min

---

## Slide 2a

**Title:** Fuzzing is a feedback loop

**On-slide content:** One figure. Caption: "Coverage feedback separates grey-box fuzzing from blind random testing."

**Visual:** Own loop diagram [not in paper as a figure].
- Main loop: seed pool → pick a seed → mutate → execute
- After "execute", two separate checks:
  - Bug oracle: is this a bug? Yes → report it
  - New coverage? Yes → back into the seed pool. No → discard
- Around the loop: "repeat until the time budget runs out"

**Speaker notes**
- Fuzzing: run a program many times with changing inputs and watch what happens
- Walk the loop once, pointing at each box
- Two checks, two questions: "is it a bug?" and "did we see anything new?"
- Coverage is the memory of the loop: it decides what is worth keeping
- Paper's budget: one hour per contract

**Shared definitions for the whole team** (reference, not for the slide)

| Term | Meaning |
|---|---|
| Test case | One complete input. For contracts: an ordered list of transactions |
| Seed | A test case kept as a starting point for new ones |
| Seed pool | The collection of kept seeds |
| Mutation | Changing a seed slightly to make a new test case |
| Execution | Actually running the contract with the test case |
| Coverage feedback | Which branches (yes/no sides of each `if`) were reached; new branch → keep |
| Bug oracle | The rule that decides whether an execution counts as a bug |
| Replayable test case | One with all the transaction data needed to run it again |
| Time budget | How long the fuzzer may run |

**Q&A backup**
- The paper uses "transaction sequence", "test case" and "seed" interchangeably (p.4, footnote 1). We separate them for clarity.
- Black-box fuzzers have no coverage feedback; the paper names ContractFuzzer as one (p.11).

**Source:** General fuzzing background [not in paper as an explanation]. Terms appear in §II-C (p.3), §III-A (p.4), §IV-C (p.6–7). One-hour budget: §V (p.8–10).

**Time:** 1 min

---

## Slide 2b [not in paper: own toy example]

**Title:** Keeping what is new leads the fuzzer to the bug

**On-slide content:** One table, with the toy function beside it.

| Round | Test case | Branches reached | New coverage? | Decision |
|---|---|---|---|---|
| 0 | `check(0)` | A-false | yes (first run) | keep → seed |
| 1 | `check(5)`, mutated from 0 | A-false | no | discard |
| 2 | `check(151)`, mutated from 0 | A-true, B-false | yes | keep → seed |
| 3 | `check(152)`, mutated from 151 | A-true, B-true | yes | keep, and the bug oracle fires → report `check(152)` |

**Visual:** The table above plus this code:

```solidity
function check(uint x) {
  if (x > 100) {          // branch A
    if (x % 2 == 0) {     // branch B
      bug();
    }
  }
}
```

**Speaker notes**
- The code: a number x comes in. Is it over 100? If yes, is it even? If yes, bug
- `x % 2 == 0` means "x divided by 2 leaves nothing over", so x is even
- Round 1: 5 takes the same path as 0, nothing learned, thrown away
- Round 2: 151 gets through the first door, so it is kept
- Round 3: one small step from 151 to 152 opens the second door
- Remember this rule. Slide 8 shows where it fails for contracts

**Source:** [not in paper]

**Time:** 1 min (estimate)

---

## Slide 2c

**Title:** For smart contracts, an input is a sequence of transactions

**On-slide content**
- Test case = ordered list of transactions, run on a local EVM emulator
- Each transaction: sender, function + arguments, ether value
- Inside a transaction, mutate the arguments: f(0) → f(33)
- Inside a transaction, mutate the sender: deployer ↔ regular user
- Across the sequence, mutate the order: insert, remove, swap

**Visual:** Own diagram: three transaction cards in a row, each showing sender, function + arguments, and ether value. Mark which part each mutation changes. Use f, g and h from Fig 1 so the audience meets them early.

**Speaker notes**
- In 2b the input was one number; here it is a short story of several transactions
- Nothing touches the real Ethereum network; it runs on an emulator (Nethermind EVM)
- Two levels, three things that change: arguments and sender inside one transaction, order across the sequence
- Closing line: "The order level is where it gets hard. We'll come back to this."

**Q&A backup**
- SMARTIAN treats the ether amount as one more argument (§IV-B, p.6).
- This slide borrows a little from Gao's §IV-C1. Tell Gao, so it is not explained twice.

**Source:** §I (p.1), §II-A (p.2), §IV-C1 (p.6), §IV-D (p.7)

**Time:** 1 min

---

## Slide 3 *(can be merged with slide 4)*

**Title:** A practical testing tool needs three things

**On-slide content**
1. **Replayable test cases:** complete data anyone can rerun
2. **Publicly available:** the tool, and ideally its benchmark
3. **Various bug classes**, not just one or two

Counter-example: Oyente gives only terse input information.

**Visual:** Three numbered requirements, text only. If merged, they become the column headings of the slide 4 table.

**Speaker notes**
- A replayable test case is evidence: anyone can rerun it and see the bug
- Without it, you have only a text report to trust
- Oyente's case: another paper reports that it marks infeasible paths as feasible, so it warns about things that cannot happen
- Public: other researchers can check the claims
- Many classes: a tool for one bug type leaves the rest unchecked

**Q&A backup**
- The paper's list says only "publicly available". The benchmark part comes from its second complaint about existing tools (both p.1).
- "Various bug classes" is never given a number.
- Replayable cases also let researchers measure coverage and compare tools fairly (p.1, p.3).

**Source:** §I (p.1), §II-C (p.3)

**Time:** 1 min

---

## Slide 4

**Title:** No existing fuzzer meets all three needs

**On-slide content:** One table, condensed from Table II.

| Tool | Kind | Replayable | Public tool | Public benchmark | Bytecode | Bug classes (of 13) |
|---|---|---|---|---|---|---|
| Manticore | Symbolic executor | ✓ | ✓ | ✓ | ✓ | 9 |
| Mythril | Symbolic executor | partial | ✓ | ✗ | ✓ | 11 |
| Echidna | Fuzzer | ✓ | ✓ | ✓ | ✗ | 1 |
| ILF | Fuzzer | ✓ | ✓ | ✗ | ✓ | 7 |
| sFuzz | Fuzzer | ✗ | ✓ | ✗ | ✓ | 6 |
| **SMARTIAN** | Fuzzer | ✓ | ✓ | ✓ | ✓ | 13 |

Caption: "Selected from the 23 tools in Table II; ticks are the authors' own assessment."

**Visual:** Rebuild the table from Table II (PDF p.3, top, full width). Do not crop it; the original is too dense to read on screen.

**Speaker notes**
- Three kinds: static analyzers read the code without running it; symbolic executors solve for inputs that reach each path; fuzzers actually run the code
- The claim is about fuzzers: "none of the current smart contract fuzzers satisfies them all"
- Manticore passes all three columns, but it is a symbolic executor
- Echidna: assertion failures only, plus custom properties the user writes. ILF: no integer bugs
- Bytecode: can test a contract whose source code is not published. Useful, but not one of the three needs
- A ✓ in the bug columns means "has an oracle for this class", not "detects it equally well"

**Q&A backup**
- Mythril "partial": prints only bug-triggering cases, not ones that increase coverage (note b).
- sFuzz: an older version did produce replayable cases (note d).
- SMARTIAN's full row is partly built in: the 13 classes come from what other tools detect, and SMARTIAN was then built to cover them.
- ILF comes close: replayable, public, 7 classes. It misses on the benchmark and on integer bugs.

**Source:** Table II and §II-C (p.3); fuzzer claim and Echidna: §I (p.1)

**Time:** 1.5 min

---

## Slide 5

**Title:** SMARTIAN targets 13 bug classes

**On-slide content:** One table.

| Class | In one line |
|---|---|
| **RE** Reentrancy | Called again before the first call has finished updating |
| **IB** Integer bug | A number wraps past its limit |
| **ME** Mishandled exception | A failed call goes unnoticed |
| **BD** Block state dependency | Block time or number decides an ether transfer |
| Also covered | AF, AW, CH, EL, MS, SC, TO; optional: FE, RV |

**Visual:** The table above, condensed from Table I (PDF p.2, right column). Highlight the first four rows: these are the classes in the paper's known-bug benchmarks.

**Speaker notes**
- RE: the callee's code runs before the caller has updated its records, so funds can be withdrawn twice. This is The DAO bug
- IB: like an odometer rolling over; the check sees a wrong number and is fooled
- ME: a failed send or call only returns "false"; if nobody checks, the contract carries on as if it had worked
- BD: a transfer depends on block data, which is predictable and partly under the block producer's control
- How chosen: every class existing fuzzers handle, plus others detectable without excessive false positives; related ones merged
- Bridge: "But these are not the hardest problem." Paper: "…there is a critical technical challenge…"

**Lookup for the other nine** (reference, not for the slide)

| ID | Name | Plain meaning |
|---|---|---|
| AF | Assertion failure | A condition the programmer said must always hold is broken |
| AW | Arbitrary write | An attacker can overwrite any storage data |
| CH | Control-flow hijack | An attacker chooses which code runs next |
| EL | Ether leak | Any user can take ether out |
| MS | Multiple send | Ether is sent several times in one transaction; a form of denial of service |
| SC | Suicidal contract | Any user can destroy the contract |
| TO | tx.origin use | Checks who started the transaction, not who is calling |
| FE | Freezing ether (optional) | Ether can enter but never leave; a liveness property, hard to show by testing |
| RV | Requirement violation (optional) | A `require` check fails; debatable whether that is a bug |

**Q&A backup**
- Merged: timestamp + block number → BD; gasless send → ME (p.3).
- IB today: the paper compiled with solc 0.4.25 (p.7). Since Solidity 0.8, overflow is checked automatically [not in paper].
- BD today: the paper predates the Merge. Block times now follow 12-second slots, so shifting the time is much harder, but the values are still predictable [not in paper].

**Source:** Table I and §II-B (p.2–3); known-bug benchmarks B1 (IB) and B2 (BD, ME, RE): §V-A3 (p.8); bridge quote: §I (p.1, right column)

**Time:** 1 min

---

# Act 2: Problem formulation

## Slide 6

**Title:** Contracts remember: storage persists across transactions

**On-slide content**
- Storage stays; memory and stack do not
- Each transaction reads what earlier ones wrote
- A slot holds only its latest value; a reverted transaction changes nothing [not in paper]
- Same transactions, different order, different result

**Visual:** Own diagram, two parts.
- Fig 1's storage as numbered slots: 0 owner, 1 stateA, 2 stateB, 3 CONST [not in paper: inferred from Solidity's storage layout]
- Two routes from a balance of 10 [not in paper]:
  - Route A: +2 → 12, then −12 → **0**
  - Route B: −12 fails (only 10 available), then +2 → **12**

**Speaker notes**
- Storage is the contract's notebook; memory and stack are scrap paper, thrown away after each run
- Writing to a slot replaces the old value; the contract keeps no history of it
- Walk the two routes: same two steps, order swapped, 0 versus 12
- The deployer's address is typically saved in storage at the start; that is how a contract knows its owner
- So for a contract, the order of the input is part of the input

**Q&A backup**
- "Replaces, not adds": in +2, the contract reads 10, computes 12, then writes 12 over it.
- CONST takes a slot because Fig 1 does not declare it with the keyword `constant` [not in paper].
- A reverted transaction still costs gas [not in paper].

**Source:** §II-A (p.2); variables from Fig 1 (p.3)

**Time:** 1 min

---

## Slide 7

**Title:** This 22-line contract hides its bug behind the order of three transactions

**On-slide content:** One figure. Caption: "The bug fires with, for example, [f(33) from the deployer, g(72), h()]."

**Visual:** Fig 1, PDF p.3, right column. Retype the code rather than cropping it, and **keep the original line numbers**: Gao's part and the paper refer to lines 12, 15, 16 and 20. Mark those lines.

**Speaker notes** (line by line)
- **Lines 3–6:** four boxes in storage: owner, stateA, stateB, and CONST, which is 32
- **Lines 8–10, constructor:** runs once, at deployment. `msg.sender` is whoever sends the transaction, so the deployer is saved as owner
- **Lines 11–13, f(x):** if the sender is the owner, write x into stateA. Anyone else: nothing happens
- **Lines 14–18, g(y):** `%` means remainder. If stateA divided by 32 leaves 1, write y − 10 into stateB. 33 works: 32 + 1
- **Lines 19–21, h():** if stateB is 62, the bug fires. 72 − 10 = 62, so g needs 72
- **The point:** the values are findable. Line 15 is a 1-in-32 chance; line 20 is harder, but known techniques solve it. The order is the problem

**Q&A backup**
- 33 is one choice of many (1, 65, 97… also work) [not in paper: follows from line 15]. For g, only 72 works.
- Line 20: SMARTIAN borrows grey-box concolic testing from Eclipser (p.4).
- `bug()` stands for any harmful action; the code is a teaching example [not in paper].
- `function C()` is the old way to write a constructor; newer Solidity uses the word `constructor` [not in paper].

**Source:** Fig 1 (p.3, right column); §III-A (p.3 right column – p.4 left column)

**Time:** 1.5 min

---

## Slide 8

**Title:** Coverage cannot tell a critical sequence from a dead end

**On-slide content:** One table, with one line above and one below.

Above, the objection: *"Just shuffle the transaction order randomly."*

| | S_A = [f(33), g(0), h()] | S_B = [f(33), h(), g(0)] |
|---|---|---|
| Branches reached | f-true, g-true, h-false | f-true, g-true, h-false |
| Does h see what g wrote? | **Yes** | **No** |
| Can changing arguments reach the bug? | **Yes:** g(0) → g(72) | **No** |

Below, the reply: "Same coverage. If S_B is already in the pool, S_A is thrown away."

**Visual:** The table above (own layout; the two sequences are from p.4). Optional: an arrow from g to h in S_A for "written, then read", and no arrow in S_B.

**Speaker notes**
- Start with a bad seed: [f, h, g]. h runs before g has written anything, so no arguments can help
- Objection: then shuffle the order. Fair, and existing fuzzers do
- Reply: the right order may turn up, but the fuzzer cannot recognise it
- Compare the rows: identical branches, so S_A looks like nothing new
- Yet S_A is one change away from the bug. This is the 2b rule failing
- Coverage records which branches were reached. It does not record their order, or whether h read g's value

**Q&A backup**
- Swapping h and g in S_B gives S_A. But S_A is then discarded for adding no coverage, so the fuzzer cannot build on it.
- A lucky double change (new order and g(72) at once) could still hit the bug; it is just very unlikely [not in paper].
- What h reads in S_A: 0 − 10 wraps around to a huge number, not 62, so h is still false [not in paper: old Solidity behaviour].
- Data-flow feedback is also only a proxy for "close to a bug", just a finer one than branch coverage.
- For Gao: the paper reuses S_A in §III-B under the name **S₁** (p.4, right column).

**Source:** §III-A (p.4, left column); the general point is also in §I (p.1, right column)

**Time:** 1.5 min

---

## Slide 9

**Title:** The problem: generate and recognise critical sequences

**On-slide content**
- Fig 1 bug, one hour each: Echidna ✗, ILF ✗, sFuzz ✗
- SMARTIAN: found within a few seconds
- Given a stateful contract, a fuzzer must:
  1. **Generate** sequences in the right order, with the right sender
  2. **Recognise** which ones are worth keeping, which code coverage alone cannot do

**Visual:** A small result strip for the four fuzzers, then the two-part problem statement. The statement is our wording [not in paper as a formal statement].

**Speaker notes**
- Three public fuzzers, one hour each, on a 22-line contract: none found it
- SMARTIAN: a few seconds
- Two separate problems: making the right sequence, and knowing it is right
- Handoff: "Gao will show how SMARTIAN does both, with static analysis and data-flow feedback."

**Q&A backup**
- Authors' own toy example: it shows the problem exists, not how common it is.
- Useful follow-up from §III-B4 (p.5, Gao's section): with its analyses switched off, SMARTIAN also failed on Fig 1 after one hour.

**OPEN QUESTION (undecided):** where does the §I contributions list go?
> **[PLACEHOLDER: contributions, §I, p.2 left column]** (1) static analysis that generates the initial seed pool; (2) data-flow-based feedback; (3) SMARTIAN, the open-source fuzzer; (4) a public benchmark of 500 real-world contracts.

Suggestion: let Gao open with it. Contributions 1 and 2 answer the two halves of the problem statement, and this part is already over time.

**Source:** §III-A, "Preliminary experiments" (p.4, left column); sender point: §II-A (p.2)

**Time:** 0.5 min

---

# Critique points to keep in mind (not on slides)

- **Fig 1 is the authors' own toy.** It proves the problem can exist, not that it is common.
- **"Critical transaction sequence" is never formally defined.** In practice, a sequence is kept when it shows a new storage write→read pair or new code (p.6). That is still a proxy.
- **Data-flow feedback is a proxy too,** only finer than branch coverage.
- **Table II favours SMARTIAN by design.** Its columns are all classes from existing fuzzers plus selected ones from other work (p.2).
- **ILF nearly qualifies.** "Various bug classes" has no threshold.
- **Old compiler:** solc 0.4.25 (p.7). Solidity 0.8 and later checks overflow automatically [not in paper].
- **BD assumptions are from the proof-of-work era.** Slots are now 12 s, but timestamps are still predictable [not in paper].

---

# Likely Q&A for this part

Reference only; no slide needed.

**1. Why not just randomly reorder transactions?**
- Finding the right order by chance is possible. Recognising it is the problem: S_A and S_B have the same coverage, so S_A is discarded (p.4).
- SMARTIAN also swaps transactions randomly (p.6). What it adds is good starting sequences and feedback that notices S_A.
- Evidence: with those analyses switched off, it failed on Fig 1 in one hour (p.5).

**2. How exactly is a "critical" sequence defined?**
- It is not formally defined. §I describes one that changes the persistent state "in a critical way" (p.1).
- The working rule is: keep a seed that shows a previously unseen data flow or covers new code (p.6).
- That is a proxy. A new write→read pair is not always closer to a bug.

**3. Is Fig 1 convincing evidence, given that the authors wrote it?**
- As proof that the problem exists, yes. As proof that it is common, no.
- The better evidence is §V-B: on 58 real contracts, the analyses found about 22% more unique bugs on average (p.8).
- The same test showed only 1% more instruction coverage (p.8–9). That supports the claim that coverage misses something.

**4. Manticore meets all three requirements, so why not use it?**
- Correct on Table II, with 9 classes. The paper's claim is limited to fuzzers.
- In the paper's one-hour tests, SMARTIAN found 4.8× as many known bugs as Manticore on 32 contracts from B1, and 1.8× as many on B2 (p.9–10).
- Symbolic execution solves for each path, and paths multiply quickly with every extra transaction [not in paper].

**5. Why these 13 bug classes?**
- All classes from existing fuzzers, plus others detectable without excessive false positives, with close relatives merged (p.2–3).
- The authors say there is no general consensus on bug classes (p.2), so any list is a choice.
- Not all carry equal weight: FE and RV are optional (p.2), and AF is left out of the large-scale results as debatable (p.10).

**6. How does SMARTIAN differ from ILF or Harvey on transaction ordering?**
- ILF learns likely sequences with a machine-learning model. The paper objects that the result is not deterministic (p.5).
- Harvey forcefully changes state variables to see which functions react, then randomly prepends other transactions. The paper says this scales poorly to contracts with many functions (p.5).
- SMARTIAN reads from the bytecode which function writes and which reads each variable. The paper also calls its approach complementary to ILF (p.5).

**7. Can't an LLM just read the code and find these bugs?**
- An LLM that only reads code works like static analysis: its output is a text report, the problem §II-C criticises [not in paper]. A replayable test case is evidence.
- Concede this: newer LLM agents also write exploits and run them, such as A1 (Gervais and Zhou, 2025) [not in paper]. There too, the run is the proof, not the model's opinion.
- PropertyGPT (NDSS 2025) checks its LLM-written properties with a dedicated prover [not in paper]. *To verify before saying it: that the prover is based on symbolic execution. The sources found confirm only "dedicated prover".*

**8. In S_A, g(0) computes 0 − 10. Isn't that already an integer bug?**
- Yes, it wraps around in old Solidity, and the result is written to storage. By the paper's own IB rule (p.7), it would probably raise an alarm [not in paper: inference].
- Fig 1 is only about reaching `bug()` on line 20. The underflow is a side effect the authors do not discuss.
- It does not change the argument about order.

---

# External sources (for the [not in paper] points)

- The DAO, "more than $60 million": [Fortune, June 2016](https://fortune.com/2016/06/18/blockchain-vc-fund-hacked/)
- The DAO, USD 50 million and the hard fork: [The Block, June 2026](https://www.theblock.co/post/405248/ethereum-130-million-security-fund-the-dao-hack-10-years)
- PropertyGPT: [arXiv 2405.02580](https://arxiv.org/abs/2405.02580)
- A1, "AI Agent Smart Contract Exploit Generation": [arXiv 2507.05558](https://arxiv.org/abs/2507.05558)

These were checked through search summaries, not read in full. Open them before citing. Points marked [not in paper] with no source listed are general background or inference.
