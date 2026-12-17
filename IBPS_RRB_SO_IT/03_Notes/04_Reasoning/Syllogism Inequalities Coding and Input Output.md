---
title: Syllogism Inequalities Coding and Input Output
syllabus_refs: [P1-2.2]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources: [https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/, https://www.oliveboard.in/ibps-rrb-it-officer-syllabus/, https://www.adda247.com/jobs/wp-content/uploads/2025/12/29175000/IBPS-RRB-PO-Mains-2025-Memory-Based-Paper.pdf]
priority: high
---

# Syllogism Inequalities Coding and Input Output

> [!exam-focus]
> **How this topic is tested**: These four high-accuracy topics are your primary "speed bank" in Reasoning (estimate: 8–12 marks combined across Machine Input-Output 5 Qs, Coding-Decoding 1–5 Qs, plus Syllogism/Inequalities sets rotating across Scale-II/III papers, derived from BankersAdda Dec 2025 analysis and 2021–2025 RRB Mains papers). Each question carries 1 mark (`-0.25` wrong).

## Core explanation

While puzzles require 4–6 minutes per set, Syllogisms, Inequalities, Coding-Decoding, and Machine Input-Output reward pattern recognition with **near-100% accuracy in 30–90 seconds per question**. Clearing these early protects your sectional cut-off and leaves clean mental bandwidth for puzzles.

### 1. Syllogisms (`Only` and `Only a few` traps)
In IBPS Mains / Scale-II exams, standard Venn diagrams must handle two modern quantifiers rigorously:
- **`Only A are B`**: Equivalent to **"All B are A"**, AND `B` cannot share a positive relationship with *any* other element outside `A` (except where statements explicitly link them). Mark `B*` inside `A` to forbid extra overlap!
- **`Only a few A are B`**: Strictly means **BOTH `Some A are B` AND `Some A are not B`** are definitely true simultaneously. Therefore, `All A being B is a possibility` is **FALSE**, whereas `All B being A is a possibility` remains **TRUE**!
- **`Either-Or` complementary pairs**: Requires (1) both individual conclusions are false/doubtful, (2) same subject-predicate elements, and (3) one of the valid pairs: `Some + No`, `All + Some not` (same order), or `Some + Some not`! (`All + No` is **neither-nor**, never `Either-Or`!).

### 2. Direct & Coded Inequalities
Translate coded symbols (`@`, `#`, `$`, `%`, `&`) once into a 2×2 key grid (`>`, `>=`, `<`, `<=`, `=`), then chain paths visually. Two outcomes hold: (a) a definite single relation holds if all signs along the path point in the same direction (and `=`/`>=` priority yields `>` if even one strict `>` appears), or (b) **Either-Or** holds between two false conclusions only when both elements have **no definite relation** (`>` meets `<` between them) AND the two conclusions together cover all three possibilities (`>`, `<`, `=`, e.g., `A >= B` and `A < B`, OR three symbols across `>`, `=`, `<`).

### 3. Machine Input-Output (Mains Dual-Shift Pattern)
In IBPS RRB Scale-II (5 questions in Dec 2025), Machine Input-Output shifts **both words and numbers simultaneously** from outer ends inward or left-to-right per step—or applies **mathematical digit operations** (sum of digits, square of difference, vowel-to-next-letter, consonant reverse alphabetical) inside a 3–5 step box/row machine. Always inspect the **last step first** to learn the final arrangement order, then compare Input → Step 1 to see whether words pick alphabetically/by length/by last letter and whether numbers sort ascending/descending or transform digit-by-digit.

| Topic | Fast Solve Technique | Common Trap to Avoid |
|---|---|---|
| **Syllogism (`Only a few`)** | Draw `A ∩ B` plus a `×` slash from part of `A` to `B` | Treating `"Only a few A are B"` as `"Only a few B are A"` (not symmetric!) |
| **Coded Inequality** | Write `<` / `<=` / `=` / `>=` / `>` grid in 15 sec; flip reversed operand pairs (`B @ A` -> invert symbol) | Applying `Either-Or` when `A > B` is definitely false because `A = B` is impossible, or ignoring `A >= B` vs `B < A` order |
| **Chinese / Condition Coding** | Compare sentences pairwise; only isolate words asked | Ignoring 2–3 IF/ELSE condition bullets (e.g., first-last both vowels → interchange codes) |
| **Machine Input-Output** | Compare `Input` vs `Step 1` vs `Last Step` before touching Q1 | Assuming Step 1 moves the same element on the left & right without checking whether numbers alternate odd/even |

```mermaid
flowchart LR
  IO["Inspect Input vs Final Step"] --> R["Identify Sorting / Operation Rule"]
  R --> S1["Compare Input to Step 1 (Direction and Pairs)"]
  S1 --> V["Test Rule on Step 2"]
  V --> Q["Trace Only Needed Step (All 5 Qs in 4 min)"]
```

The flow diagram captures the three-glance protocol for Machine Input-Output: checking the final step reveals the target sorting or digit-transformation rule, checking Step 1 identifies which end receives words vs numbers, and validating Step 2 prevents misreading alternating odd/even or vowel/consonant rules before writing down the remaining steps once to answer all 5 questions cleanly.

## Mnemonics

- **`OAF = Some + Some Not`**: Whenever you read `"Only a few A are B"`, lock two ticks immediately: `Some A are B` (Yes) and `All A can be B` (NO!).
- **`ALL + NO = NO GO`**: For `Either-Or` in Syllogism, `All + No` is NEVER `Either-Or`; valid pairs are `Some + No`, `All + Some not` (same subject-predicate order), or `Some + Some not`.
- **Inequality Priority**: `>` beats `>=` beats `=`; opposing signs (`> ... <`) kill any definite relation and trigger the 3-sign check (`>`, `<`, `=`) for `Either-Or`.

## Related notes

- [[Seating Arrangements and Complex Puzzles]]
- [[Blood Relations Directions Ranking and Series]]
- [[Data Sufficiency and Critical Reasoning]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (`2025`, RRB PO / Scale-II Reasoning Memory-Based, Q1–Q3)**: `"Only a few books are copies / All copies are markers / Some markers are pens / No pens are paper"` and `"Only cups are mugs / Some cups are table"` ([Adda247 2025 Memory-Based PDF](https://www.adda247.com/jobs/wp-content/uploads/2025/12/29175000/IBPS-RRB-PO-Mains-2025-Memory-Based-Paper.pdf)).
- **PYQ (`2025`, IBPS RRB Scale-II Analysis, Dec 28, 2025)**: Machine Input-Output (5 Qs) + Coding (1 Q) featured directly in the 40-Q Reasoning paper ([BankersAdda Analysis](https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/)).
- **Expected (`P1-2.2`)**: Condition-based letter/number/symbol coding (3–5 Qs) and 5-step dual-rule Machine Input-Output mixing word letter-count shifts with odd/even arithmetic operations.

> [!summary] Quick revision
> - `"Only A are B"` = `"All B are A"` (with `B` exclusive to `A`); `"Only a few A are B"` = `"Some A are B"` + `"Some A are not B"`.
> - Valid Syllogism `Either-Or`: `Some + No`, `All + Some not`, `Some + Some not` (never `All + No`).
> - Coded Inequality `Either-Or`: only when path has opposing signs AND two conclusions cover all 3 signs (`>`, `<`, `=`).
> - Machine Input-Output: check `Last Step` first to know the target rule, then `Input -> Step 1` for shift direction.
> - Solve these speed sets in the **first 10–12 minutes** before entering long puzzles.
