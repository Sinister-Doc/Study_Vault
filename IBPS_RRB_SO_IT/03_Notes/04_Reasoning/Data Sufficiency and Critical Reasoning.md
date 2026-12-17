---
title: Data Sufficiency and Critical Reasoning
syllabus_refs: [P1-2.4]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources: [https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/, https://www.oliveboard.in/ibps-rrb-it-officer-syllabus/, https://www.adda247.com/jobs/wp-content/uploads/2025/12/29175000/IBPS-RRB-PO-Mains-2025-Memory-Based-Paper.pdf]
priority: normal
---

# Data Sufficiency and Critical Reasoning

> [!exam-focus]
> **How this topic is tested**: Data Sufficiency (`3` Qs) and Critical/Logical Reasoning (`4` Qs: Statement-Argument & Statement-Inference) together accounted for `7` out of `40` questions in the 28 Dec 2025 IBPS RRB Officer Scale-II exam (estimate derived from BankersAdda analysis). Both reward disciplined logic over brute computation, carry 1 mark each (`-0.25` penalty), and separate top scorers from guesswork casualties.

## Core explanation

### 1. Data Sufficiency (2-Statement & 3-Statement)
Data Sufficiency does **not** ask you to find the full answer if uniqueness is already proven or disproven; it asks **which minimal combination of statements guarantees a unique, unambiguous answer** to the prompt.
- **Uniqueness test**: If a question asks `"On which day does S go for trip?"` and Statement I alone leaves two valid days (e.g., Thursday or Friday), Statement I is **NOT sufficient**. If Statement I gives an impossible contradiction or leaves `Male/Female` ambiguity on `"How is A related to B?"`, it is insufficient.
- **Isolation rule**: Test Statement I completely alone **first**, then **forget everything inside Statement I** before testing Statement II alone! Most DS errors happen when candidates unconsciously carry a clue from Statement I into their check of Statement II and mistakenly pick `"Only II"` instead of `"Both I and II together"`.
- **Either-Or trap**: Even if Statement I gives `X = Tuesday` and Statement II independently gives `X = Thursday` (rare in good mocks, impossible in consistent IBPS stems, though directional answers like `"Yes"` vs `"No"` count as definite answers!), `"Either I or II is sufficient"` means each individual statement yields a **unique** answer on its own.

### 2. Critical / Logical Reasoning
Critical Reasoning evaluates everyday executive judgment under strict logical scope (`Statement -> Assumption / Argument / Inference / Course of Action / Cause & Effect`):

| Question Type | Exact Test Criterion | Instant Elimination Triggers |
|---|---|---|
| **Assumption** | Unstated premise the author *must believe* for the statement to make sense | Too extreme (`only`, `always`, `every`, `must`), restates the statement verbatim, or introduces unrelated out-of-scope consequences |
| **Strong vs Weak Argument** | Directly tied to statement, backed by logic/cause-effect, realistic, non-trivial | Mere opinion/comparison (`"Yes, because Country X did it"` without mechanism), emotional appeal, vague fear-mongering |
| **Inference vs Conclusion** | **Inference**: logically implied *without* adding outside assumptions. **Conclusion**: direct summary/deduction | Adding outside real-world knowledge not supported by the passage; generalizing `"some"` into `"all"` |
| **Course of Action** | Practical, legal, proportional administrative step that reduces/solves the stated problem | Extreme/punitive overreach (`"Ban all online banking because of phishing"`), impractical overnight mandates |
| **Cause & Effect** | Check temporal order and shared common cause | Confusing two independent effects of a third hidden cause as cause-and-effect of each other |

```mermaid
flowchart TD
  DS["Read DS Question Stem"] --> I["Test Statement I Alone"]
  I --> II["Reset Memory: Test Statement II Alone"]
  II --> C{"Check Both Individual Results"}
  C -- "Both Alone Unique" --> EO["Choose Either I or II"]
  C -- "Only One Unique" --> ONE["Choose Only I or Only II"]
  C -- "Neither Unique Alone" --> MERGE["Combine I + II"]
  MERGE --> U{"Unique Answer Now?"}
  U -- "Yes" --> BOTH["Choose Both I and II Together"]
  U -- "No" --> NEITHER["Choose Neither / Not Sufficient"]
```

The decision tree enforces the **strict memory-reset rule** between Statement I and Statement II in Data Sufficiency. By isolating Statement I first, resetting all assumptions to test Statement II independently, and combining them only when both individually fail, you avoid the classic error of leaking Statement I constraints into Statement II.

## Mnemonics

- **DS = `I` -> `Reset` -> `II` -> `I+II`**: Never combine `I` and `II` until both have failed independently.
- **Extreme Words Kill Critical Options**: In Assumptions and Inferences, words like `"only"`, `"solely"`, `"all"`, `"always"`, `"never"`, `"impossible"` are almost always invalid traps unless the passage explicitly states an absolute rule.
- **Course of Action = `P-L-P`**: **Practical**, **Legal**, **Proportional** to the stated problem.

## Related notes

- [[Seating Arrangements and Complex Puzzles]]
- [[Syllogism Inequalities Coding and Input Output]]
- [[Reading Comprehension and Cloze Test]]
- [[Blood Relations Directions Ranking and Series]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (`2025`, RRB PO / Scale-II Reasoning Memory-Based, Q10–Q11)**: Data Sufficiency on 6 persons (`P`–`U`) trip days Monday–Saturday and `"Against"` Chinese coding sufficiency ([Adda247 2025 Memory-Based PDF](https://www.adda247.com/jobs/wp-content/uploads/2025/12/29175000/IBPS-RRB-PO-Mains-2025-Memory-Based-Paper.pdf)).
- **PYQ (`2025`, IBPS RRB Scale-II Exam Analysis, Dec 28, 2025)**: Data Sufficiency (`3` Qs) and Logical Reasoning (`4` Qs: Statement & Argument, Statement & Inference) ([BankersAdda Analysis](https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/)).
- **Expected (`P1-2.4`)**: Banking/cybersecurity policy passage followed by Statement-Inference and Strong/Weak Argument questions, plus 2-statement circular-seating Data Sufficiency.

> [!summary] Quick revision
> - In Data Sufficiency, **reset your scratchpad** after Statement I before touching Statement II.
> - A statement proving the answer is definitively **"No"** is still **sufficient** for a Yes/No question!
> - In Critical Reasoning, never import outside knowledge; judge strictly within the statement's scope.
> - Reject extreme qualifiers (`only`, `always`, `every`) in Inference/Assumption unless mirrored in the stem.
> - Test both `"Independent effects of a common cause"` and `"Temporal order"` before picking Cause & Effect.
