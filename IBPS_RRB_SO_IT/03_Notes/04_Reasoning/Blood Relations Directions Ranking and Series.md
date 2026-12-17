---
title: Blood Relations Directions Ranking and Series
syllabus_refs: [P1-2.3]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources: [https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/, https://www.oliveboard.in/ibps-rrb-it-officer-syllabus/, https://www.adda247.com/jobs/wp-content/uploads/2025/12/29175000/IBPS-RRB-PO-Mains-2025-Memory-Based-Paper.pdf]
priority: normal
---

# Blood Relations Directions Ranking and Series

> [!exam-focus]
> **How this topic is tested**: Miscellaneous verbal and spatial questions contribute roughly 7–10 quick marks in Scale-II Reasoning (estimate: 4 Qs Paragraph/Coded Direction Sense + 2 Qs Blood Relations + 1 Q Word Rearrangement in the 28 Dec 2025 Scale-II paper, derived from BankersAdda analysis). They carry 1 mark each (`-0.25` wrong) and are ideal Section-Openers in your first 10 minutes.

## Core explanation

Miscellaneous Reasoning topics sit in the sweet spot of high accuracy and predictable diagramming. Unlike open-ended puzzles, a Blood Relation paragraph or a Direction Sense grid has a single deterministic spatial/family graph that takes 90–150 seconds to draw cleanly and immediately unlocks 2–4 questions.

### 1. Blood Relations (Paragraph & Coded)
Use unambiguous family notation every time: `+` for male, `-` for female, `=` for married couples, vertical line `|` for parent-to-child generation gap, horizontal dash `-` for siblings. **Never guess gender from a name** ("Kiran", "Sonu", or single-letter `A`–`H` can be any gender unless explicitly stated as father/mother/husband/wife/brother/sister/son/daughter). In coded relations (`A # B` = `A is father of B`), **check directionality first**—some codes define the *second* operand first (`P $ Q` means `Q is mother of P`)!

### 2. Direction Sense (Paragraph & Coded Grid)
Always draw a small compass (`N` up, `E` right, `S` down, `W` left; `NE/NW/SE/SW` at 45°) and track step lengths proportionally to scale so visual checks match arithmetic. For **shortest distance**, build a right triangle along net North-South ($\Delta y$) and net East-West ($\Delta x$) displacements and apply Pythagoras ($\sqrt{\Delta x^2 + \Delta y^2}$). Memorize key triples (`3-4-5`, `5-12-13`, `8-15-17`, `7-24-25`, `6-8-10`, `9-12-15`) to save calculation seconds.
- **Shadow rule**: At sunrise (Sun in East), shadows fall **West**; at sunset (Sun in West), shadows fall **East**.
- **Coded direction (`P @ Q (12)` = `P is 6m East of Q`)**: Notice hidden arithmetic scaling (e.g., distance = `number ÷ 2` or `number + 3`) common in Scale-II/PO Mains!

### 3. Order, Ranking, Word Rearrangement & Alphanumeric Series
- **Ranking formula**: Total in row = $\text{Left} + \text{Right} - 1$. For **minimum total with overlap** (when $\text{Left}_A + \text{Right}_B > \text{Total}$): $\text{Total}_{\min} = \text{Left}_A + \text{Right}_B - \text{Between} - 2$ (provided $\text{Between} < \min(\text{Left}_A, \text{Right}_B) - 1$).
- **Pair formation in words**: Count forward AND backward alphabetical gaps unless the question says "in the forward direction only" (convert letters to `1–26` numbers `EJOTY` = `5, 10, 15, 20, 25` to eliminate skipping mistakes).

| Subtopic | Key Formula / Rule | Mains / Scale-II Trap |
|---|---|---|
| **Blood Relations** | Generations separated strictly row-by-row | Assuming `"A is only child of B"` vs `"A has only one child"`; ignoring unstated gender in `"How is X related to Y?"` -> `"Cannot be determined"` |
| **Direction Sense** | Net $(\Delta x, \Delta y) \implies d = \sqrt{\Delta x^2 + \Delta y^2}$ | Reading `"A turns left"` after walking **South** (left turns **East**, not West!) |
| **Pair / Word Ops** | `E=5, J=10, O=15, T=20, Y=25` | Counting pairs in **one direction only** when `"both forward and backward"` is asked |
| **Alphanumeric Series** | Separate count of Vowel, Consonant, Number, Symbol | Misreading `"immediately preceded by"` (left) vs `"immediately followed by"` (right) |

```mermaid
flowchart TD
  D["Read Direction / Coded Stem"] --> S{"Check Distance Transform"}
  S -- "Direct m/km" --> P["Plot N/E/S/W Vectors"]
  S -- "Coded (e.g. n/2 or n+5)" --> T["Decode Lengths First"]
  T --> P
  P --> N["Compute Net dx and Net dy"]
  N --> H["Apply Pythagoras Triple for Shortest Path"]
```

The diagram outlines the fast vector approach for Direction Sense problems. Checking whether a coded prompt scales or shifts numeric distances prevents plugging raw numbers into a grid, while resolving horizontal ($\Delta x$) and vertical ($\Delta y$) displacements yields the exact shortest distance via Pythagorean triples without redoing intermediate legs.

## Mnemonics

- **`EJOTY` (`5-10-15-20-25`)**: Instant anchor positions for all 26 English letters (`CFILORUX` for multiples of 3).
- **`L + R - 1`**: Always subtract `1` when one person is counted from both ends; subtract `Between + 2` in overlap minimum-persons problems.
- **South = Reversed Left/Right**: When moving South, Left is East (your right on paper) and Right is West (your left on paper).

## Related notes

- [[Seating Arrangements and Complex Puzzles]]
- [[Syllogism Inequalities Coding and Input Output]]
- [[Data Sufficiency and Critical Reasoning]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (`2025`, IBPS RRB Scale-II Exam Analysis, Dec 28, 2025)**: Paragraph-based Direction Sense (4 Qs), Blood Relations (2 Qs), Word Rearrangement (1 Q) ([BankersAdda Analysis](https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/)).
- **PYQ (`2022`, IBPS RRB PO Mains Paper, Q1–Q3)**: Two friends Roy and Jay start from point A, walking multi-turn East/West/North/South segments (`2m`, turns right, shortest distance) ([BankersAdda 2022 PDF](https://www.bankersadda.com/wp-content/uploads/multisite/2023/05/18161142/IBPS-RRB-PO-Mains-Previous-Year-Paper-2022.pdf)).
- **Expected (`P1-2.3`)**: Coded Direction Sense (`A % B (14)` where distance = `14 - 4 = 10m`) combined with a 3-generation coded Blood Relation puzzle containing an unstated gender distractor.

> [!summary] Quick revision
> - Never assume gender from a person's name in Blood Relations; verify explicit parental/marital links.
> - Use `EJOTY` (`5, 10, 15, 20, 25`) for instant letter-pair counting in both forward and backward directions.
> - Check directionality in coded Blood Relations (`P # Q` may define `Q` in terms of `P`) and scaling in coded Directions.
> - Total in linear rank = `Left + Right - 1`; Minimum overlapping total = `L + R - Between - 2`.
> - Memorize Pythagorean triples `(3,4,5)`, `(5,12,13)`, `(8,15,17)`, `(7,24,25)` for instant shortest-path answers.
