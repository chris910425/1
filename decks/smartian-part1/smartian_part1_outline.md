# SMARTIAN, Part 1: research motivation and problem formulation

Full content and speaker notes. The slides themselves carry much less text: see `smartian-part1.pptx` (Raw Grid).

- **Paper:** Choi et al., "SMARTIAN: Enhancing Smart Contract Fuzzing with Static and Dynamic Data-Flow Analyses", ASE 2021
- **Covers:** §I to §III-A, ending at "…SMARTIAN was able to find the bug within just a few seconds." (PDF p.4, left column)
- **Next speaker:** Gao, from §III-B "Our Approach" (Fig 2)
- **Page numbers:** all are PDF page numbers
- **[not in paper]** marks examples, background and inference that the paper does not state

---

## Check against the PDF

Page references and table values were checked against the PDF. The Table II rows (tool columns and bug-class counts 9, 11, 1, 7, 6, 13) all match. These points did not match, or claimed more than the paper does. **Each fix is already made.** Slide numbers in this table are those of the first draft (1, 2a, 2b, 2c, 3 to 9); everywhere else they are the page numbers of the PowerPoint file.

| # | Slide | Draft said | Paper says | Fix |
|---|---|---|---|---|
| 1 | 4 | Title: "Every existing tool misses at least one" | Table II (p.3) gives Manticore ✓ on replayable, public tool and public benchmark, with 9 bug classes. The paper's limited claim is about fuzzers only (p.1). | New title, about fuzzers only |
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

- **Terminology:** the paper uses "transaction sequence", "test case" and "seed" interchangeably (p.4, footnote 1). Slide 5 separates them. Agree on this with Gao and the third speaker.
- **A tension in the paper itself:** p.1 says "all the existing tools we found suffer from one or more" of the three issues. Table II shows Manticore passing the first two, with 9 of 13 classes. A careful listener may notice, since our slide 8 counts Manticore in all three bars.
- **The "about 900 s" timestamp figure** is not in the paper. A web search found that the main proof-of-work clients rejected blocks more than about 15 s in the future. Do not say 900 s unless you can cite a source.

---

## Timing

| Slide | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Minutes | 0.25 | 1 | 0.25 | 0.5 | 1.25 | 0.75 | 0.25 | 0.75 | 0.5 | 1 | 1.5 | 1.5 | 0.5 | **10** |

These are estimates. If time is short, shorten 6 to 9. Do not cut 5, 10, 11 or 12: 12 is the core of the argument and depends on the others.

---

# Act 1: Motivation

## Slide 2

**Title:** The DAO lost 3.6 million ether to one bug

**On the slide:** 3.6M "ether stolen" and $70M "value in 2016", same size, side by side. Below: reentrancy (called again midway) / no patch (after a contract is deployed).

**Speaker notes**
- The DAO: a shared investment fund run by a contract [not in paper]
- Reentrancy: the attacker calls the withdrawal again before the first one has finished
- 3.6 million ether, about 70 million US dollars at the time
- Ordinary software gets a patch; a deployed contract does not [not in paper]
- So bugs must be found before deployment, and by automatic tools

**Q&A backup**
- "Deployed code cannot be edited" has exceptions: The DAO loss was reversed by a hard fork in July 2016, and some contracts use upgradeable proxies [not in paper]. If challenged: the exception needed the whole network to change its rules.
- USD 70M is the paper's figure; other reports say 50M or 60M, depending on the ether price used [not in paper].

**Source:** §I, p.1 (The DAO figures)

**Time:** 1 min

---

## Slide 3

**Title:** What is fuzzing and why it matters

**On the slide:** Two lines of big type, the second one stepping down to the right.

**Speaker notes**
- Fuzzing finds bugs automatically, before a contract is deployed
- That timing matters for contracts: after deployment there is no patch

**Source:** Our own link [not in paper]

**Time:** 0.25 min

---

## Slide 4

**Title:** Definition of fuzzing

**On the slide:** Quote: "Fuzzing refers to a process of **repeatedly running a program with generated inputs** …" (Manès et al., 2019).

**Speaker notes**
- Two parts: generated inputs, and running the program again and again
- The source is a survey; one of its authors, Sang Kil Cha, also wrote the SMARTIAN paper

**Q&A backup**
- Checked word for word against the PDF. The full sentence: "At a high level, fuzzing refers to a process of repeatedly running a program with generated inputs that may be syntactically or semantically malformed." Malformed = broken or unusual on purpose.
- Formal definition: fuzzing is "the execution of the PUT (Program Under Test) using input(s) sampled from an input space (the "fuzz input space") that protrudes the expected input space of the PUT". In short: feed a program inputs it was not expecting.
- Fuzz: the word comes from Miller et al., 1990, "a stream of random characters to be consumed by a target program".
- Fuzz testing: using fuzzing to test whether a program violates a security policy. Fuzzer: a program that does fuzz testing.
- These three are quoted from the authors' LINE Developers talk (YouTube, 2021, from 10:27).

**Source:** Manès et al., "The Art, Science, and Engineering of Fuzzing: A Survey", IEEE TSE 2019, abstract; reference [45] in the SMARTIAN paper [not in paper: SMARTIAN does not define fuzzing]

**Time:** 0.5 min

---

## Slide 5

**Title:** A fuzzer keeps the inputs that reach new code

**On the slide:** Loop: Seeds (one "picked") → Mutate → "test case" → Execute → New code? (coverage) → yes, keep it. Side exit: Bug? (bug oracle) → Report. Centre: repeat for one hour.

**Speaker notes**
- Walk the loop once, pointing at each step
- A test case is what gets run; a seed is a test case that was kept
- Two checks: the bug oracle asks "is it a bug?", coverage asks "did we reach new code?"
- Example: the bug is at 152. The fuzzer tries 151: not the bug, but it reaches new code, so it is kept
- One small change to 151 gives 152, the bug. Without keeping 151, the fuzzer would start from zero again
- One hour is the budget the paper uses per contract, not a rule of fuzzing
- Remember "New code?": we will see later where this check fails for contracts

**Q&A backup**
- The paper uses "transaction sequence", "test case" and "seed" interchangeably (p.4, footnote 1). We separate them for clarity.
- Black-box fuzzers have no coverage feedback; the paper names ContractFuzzer as one (p.11).
- Coverage feedback separates grey-box fuzzing from blind random testing.

**Source:** General fuzzing background [not in paper as an explanation]; 151 and 152 are our own example. Terms: §II-C (p.3), §III-A (p.4), §IV-C (p.6-7). One hour: §V (p.8-10)

**Time:** 1.25 min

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

---

## Slide 6

**Title:** Existing tools fall short in three ways

**On the slide:** Replayable: Can anyone reproduce the bug? / Public: Can anyone get the tool and data? / Broad: Can it find many kinds of bugs?

**Speaker notes**
- The authors looked at the existing tools. Not every tool has all three problems, but each has at least one
- Replayable: many tools do not produce test cases that can be run again. You get a report and have to trust it
- Public: the tool or its test data is not always available, so nobody else can check the results
- Broad: many tools cover only a few kinds of bugs

**Q&A backup**
- Example: Oyente gives only terse input information.
- "Various bug classes" is never given a number.
- The numbered list in the paper says only "publicly available". The data part comes from its second complaint about existing tools (both p.1).
- Replayable cases also let researchers measure coverage and compare tools fairly (p.1, p.3).

**Source:** §I (p.1), §II-C (p.3)

**Time:** 0.75 min

---

## Slide 7

**Title:** The paper compares 24 tools

**On the slide:** Table II, cropped from the paper (p.3).

**Speaker notes**
- Do not read the table. Just show how large the comparison is: 23 existing tools, plus SMARTIAN in the last row
- Three columns matter for us: replayable test case, available benchmark (the test data), and the 13 bug kinds on the right
- The next page counts them

**Source:** Table II (p.3)

**Time:** 0.25 min

---

## Slide 8

**Title:** Few existing tools meet each requirement

**On the slide:** Three bars out of 23 existing tools: Replayable 3, Public 7, Broad 7.

**Speaker notes**
- We counted the 23 existing tools in that table
- Replayable, 3 of 23: gives the exact steps to run the bug again
- Public, 7 of 23: shares its test data
- Broad, 7 of 23: covers 7 or more of the paper's 13 kinds of bugs. That is more than half; the cut-off is ours
- No existing fuzzer meets all three. That is the gap SMARTIAN wants to fill

**Q&A backup**
- **Manticore is in all three bars.** It is a symbolic executor, not a fuzzer, and covers 9 of 13. The paper's claim is that no current fuzzer meets all three.
- Replayable 3 = Manticore, Echidna, ILF. Full ticks only: Mythril and teEther are partial; sCompile, Harvey and Reguard are unknown.
- Public 7 counts shared test data. 18 tools are public. Tool and data both public: 6 (Zeus shares data but not the tool).
- Broad 7 = Mythril 11, Securify 10, Slither 10, Manticore 9, Remix 7, Harvey 7, ILF 7. No tool covers all 13.
- Partly built in: the 13 kinds are the authors' own list, and SMARTIAN was built to cover it.
- ILF comes closest among fuzzers: replayable, public tool, 7 kinds, but its data is not public.
- The full Table II is on the page before.

**Source:** Counted from Table II (p.3); fuzzer claim: §I (p.1)

**Time:** 0.75 min

---

## Slide 9

**Title:** SMARTIAN checks for 13 kinds of bug

**On the slide:** Big 13; beside it the 13 IDs and full names from Table I, all equal.

**Speaker notes**
- SMARTIAN is the authors' own grey-box fuzzer for smart contracts
- Grey-box: it sees some of what happens inside, such as which code ran
- No need to read the list. One to point at: RE, reentrancy, is the bug from The DAO
- FE and RV are optional

**Q&A backup**
- RE: the callee's code runs before the caller has updated its records, so funds can be withdrawn twice.
- IB: a number wraps past its limit, like an odometer rolling over; the check sees a wrong number.
- ME: a failed send or call only returns "false"; if nobody checks, the contract carries on as if it had worked.
- BD: an ether transfer depends on block data, which is predictable and partly under the block producer's control.
- How chosen: every class existing fuzzers handle, plus others detectable without excessive false positives; related ones merged.
- Merged: timestamp + block number → BD; gasless send → ME (p.3).
- IB today: the paper compiled with solc 0.4.25 (p.7). Since Solidity 0.8, overflow is checked automatically [not in paper].
- BD today: the paper predates the Merge. Block times now follow 12-second slots, so shifting the time is much harder, but the values are still predictable [not in paper].

**Source:** Table I and §II-B (p.2-3)

**Time:** 0.5 min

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

---

# Act 2: Problem formulation

## Slide 10

**Title:** Same transactions, different order, different result

**On the slide:** Row A: 10, deposit 2, 12, withdraw 12, 0. Row B: 10, withdraw 12 fails, 10, deposit 2, 12. Line: The balance is kept in storage. Each transaction reads what the last one left.

**Speaker notes**
- Link from the bug classes slide: supporting many bug types is not enough; there is a harder problem
- A simple program takes one input; a contract is tested with a sequence of transactions, and it keeps its state between them
- So the order matters
- Row A: 10, deposit 2, withdraw 12, both work, ends at 0
- Row B: withdraw 12 first, fails because there is only 10; then deposit 2, ends at 12
- A good fuzzer has to find the right order. Existing fuzzers struggle, for two reasons:
  1. Finding the right order is mostly guesswork
  2. Even when they hit the right order, they may not recognise it, and throw it away
- Link to Fig 1: "Let me show you with the example from the paper."

**Q&A backup**
- Storage is the contract's notebook; memory and stack are scrap paper, thrown away after each run.
- A reverted transaction changes nothing in storage, but still costs gas [not in paper].
- The sequences run on a local EVM emulator (Nethermind), not on the real network (p.7).
- What a fuzzer can change: the arguments and the sender inside one transaction, and the order of the sequence (§IV-C1, p.6, Gao's part).
- "Replaces, not adds": in +2, the contract reads 10, computes 12, then writes 12 over it.

**Source:** Concept: paper §I and §II-A (PDF p.1-2). The balance example is ours.

**Time:** 1 min

---

## Slide 11

**Title:** To trigger this bug, call f, then g, then h

**On the slide:** Fig 1 code, retyped with the paper's line numbers; lines 12, 15, 16, 20 marked. Beside it f(33), g(72), h().

**Speaker notes**
- **Lines 3–6:** four values in storage: owner, stateA, stateB, and CONST, which is 32
- **Lines 8–10, constructor:** runs once, at deployment. `msg.sender` is whoever sends the transaction, so the deployer is saved as owner
- **Lines 11–13, f(x):** if the sender is the owner, write x into stateA. Anyone else: nothing happens
- **Lines 14–18, g(y):** `%` means remainder. If stateA divided by 32 leaves 1, write y − 10 into stateB. 33 works: 32 + 1
- **Lines 19–21, h():** if stateB is 62, the bug fires. 72 − 10 = 62, so g needs 72
- f writes stateA and g reads it; g writes stateB and h reads it. That is why the order matters
- **The point:** the values are findable. Line 15 is a 1-in-32 chance; line 20 is harder, but known techniques solve it. The order is the problem

**Q&A backup**
- 33 is one choice of many (1, 65, 97… also work) [not in paper: follows from line 15]. For g, only 72 works.
- Line 20: SMARTIAN borrows grey-box concolic testing from Eclipser (p.4).
- `bug()` stands for any harmful action; the code is a teaching example [not in paper].
- `function C()` is the old way to write a constructor; newer Solidity uses the word `constructor` [not in paper].

**Source:** Fig 1 (p.3, right column); §III-A (p.3 right column - p.4 left column)

**Time:** 1.5 min

---

## Slide 12

**Title:** Coverage gives S_A and S_B the same score

**On the slide:** S_A = f(33), g(0), h() and S_B = f(33), h(), g(0). Same coverage.

**Speaker notes**
- S_A: f, g, h. S_B: f, h, g. In S_B, h runs before g has written anything, so no arguments can help
- Objection: then just shuffle the order. Existing fuzzers do: most use a random order, one (ILF) uses machine learning
- The paper calls this "prone to potential failure"
- And when the right order does turn up, the fuzzer cannot recognise it
- Both sequences reach the same code, so the "New code?" check from the loop says no, and S_A is thrown away
- Yet S_A is one change away from the bug: g(0) to g(72)
- Coverage shows which code ran. It does not show the order, or whether h read what g wrote

**Q&A backup**
- Swapping h and g in S_B gives S_A. But S_A is then discarded for adding no coverage, so the fuzzer cannot build on it.
- A lucky double change (new order and g(72) at once) could still hit the bug; it is just very unlikely [not in paper].
- What h reads in S_A: 0 − 10 wraps around to a huge number, not 62, so h is still false [not in paper: old Solidity behaviour].
- Data-flow feedback is also only a proxy for "close to a bug", just a finer one than branch coverage.
- For Gao: the paper reuses S_A in §III-B under the name **S₁** (p.4, right column).

**Source:** §III-A (p.4, left column); random order and machine learning: §I (p.1, right column)

**Time:** 1.5 min

---

## Slide 13

**Title:** Three fuzzers ran for an hour each and missed it

**On the slide:** Echidna, ILF, sFuzz: 60 min, not found. SMARTIAN: found in seconds. Generate the right order / Recognise that it matters.

**Speaker notes**
- Three public fuzzers, one hour each, on a 22-line contract: none found the bug
- SMARTIAN: a few seconds
- Two separate problems:
- Generate the right order: SMARTIAN uses static analysis, reading the contract before fuzzing starts
- Recognise that it matters: SMARTIAN uses data-flow feedback during fuzzing, watching who reads what was written
- Handoff: "Gao will show how SMARTIAN does both."

**Q&A backup**
- Authors' own toy example: it shows the problem exists, not how common it is.
- Useful follow-up from §III-B4 (p.5, Gao's section): with its analyses switched off, SMARTIAN also failed on Fig 1 after one hour.

**Source:** §III-A, "Preliminary experiments" (p.4, left column); the two-part statement is our wording; the two answers: §III-B (p.4-5)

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
