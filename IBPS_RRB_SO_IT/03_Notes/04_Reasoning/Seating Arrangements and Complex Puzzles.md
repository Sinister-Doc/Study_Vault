---
title: Seating Arrangements and Complex Puzzles
syllabus_refs: [P1-2.1]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources: [https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/, https://www.oliveboard.in/ibps-rrb-it-officer-syllabus/, https://www.adda247.com/jobs/wp-content/uploads/2025/12/29175000/IBPS-RRB-PO-Mains-2025-Memory-Based-Paper.pdf]
priority: high
---

# Seating Arrangements and Complex Puzzles

> [!exam-focus]
> **How this topic is tested**: Puzzles and seating arrangements consistently form the single largest block of the 40-question Reasoning test (estimate: 20 out of 40 questions across 4 sets of 5 questions each, derived from the 28 Dec 2025 IBPS RRB Officer Scale-II exam analysis on BankersAdda and BankExamsToday). Expect 1–2 extra variables (city, fruit, designation, book launch) combined with directional or uncertain-count constraints, worth 1 mark each (`-0.25` negative) inside a 30-minute section.

## Core explanation

Success in IBPS RRB Officer Scale-II Reasoning does not require solving all four puzzles blindly; it depends on **set selection and parallel case-branching**. In the December 2025 Scale-II paper, candidates encountered four 5-question puzzle sets: Days + Book Launch, Date & Month (`3 Months × 2 Dates` + Variable), Circular Seating + Variable (Fruit), and Uncertain Linear Seating. Each solved set yields 5 full marks, whereas a single missed negative constraint or unsplit two-case clue can cost 6–8 minutes and tank the entire 30-minute Reasoning window.

The fastest reliable framework is **Anchor → Direct Links → Case Split (Max 2 Parallel Grids) → Elimination**. Always begin with fixed anchors (floor numbers, months with 30 vs 31 days, top/bottom designations, or an exact directional facing clue), link maximum connected variables (entities mentioned 2–3 times), and draw a second parallel column the instant an either-or clue creates exactly two symmetrical branches instead of cramming two possibilities into one messy diagram.

| Puzzle Archetype | Scale-II Appearance Pattern | Best Anchor Strategy | Classic Exam Traps |
|---|---|---|---|
| **Circular / Square Seating (In/Out + Variable)** | 8 persons (mixed facing centre & outside) + 1 attribute | Fix an exact facing person first; use arrow notation (`^` inside, `v` outside) | Confusing "immediate right" when adjacent persons face opposite directions; "A sits 2nd to right of B" = 1 gap |
| **Uncertain Linear Row** | Single row (North or North/South) with unknown $N$ (`~15–23`) | Fix the extreme-end anchor (`3rd from left end`) and count gaps carefully | Reading "between A and B there are 3" without testing left vs right; forgetting inclusive vs exclusive end counts |
| **Month-Date / Day Scheduling** | `3 Months × 2 Dates` or `7 Days` + 1 variable | Pre-draw fixed rows; mark 30-day vs 31-day months (`Apr/Jun/Sep/Nov = 30`) | "A goes immediately before B" across month boundaries vs "A goes in a 30-day month" |
| **Designation / Floor-Flat / Box** | 7–8 designations (`CEO` down to `Peon`) or `4 Floors × 2 Flats` | Lock fixed hierarchy top-to-bottom (`senior > junior` explicitly) | Reversing "senior to" vs "junior to"; Flat `P` West of Flat `Q` ("lives immediately above" means same flat unless stated otherwise) |

```mermaid
flowchart TD
  S["Scan 40 Reasoning Qs (First 12 min: Misc)"] --> P["Pick Cleanest Puzzle Set"]
  P --> A["Lock Fixed Frame (Months / Floors / Circle)"]
  A --> B{"Clue gives >2 cases?"}
  B -- "No (1-2 cases)" --> C["Draw 2 Parallel Grids"]
  B -- "Yes" --> D["Park Clue as Short Symbol Note"]
  C --> E["Eliminate Contradiction Early"]
  D --> E
  E --> F["Verify All Negative Clues Before Answering 5 Qs"]
```

The workflow diagram above shows how to avoid puzzle-induced time traps in a strict 30-minute window. Rather than starting Question 1 blindly if it opens with a 15-line multi-variable puzzle, clear the 12–18 miscellaneous marks first, then pick the puzzle with the cleanest fixed frame (such as Month-Date or Designation) and cap branches to two parallel columns while encoding complex conditional clues as terse symbolic shorthand until one branch collapses.

## Mnemonics

- **30-day month check ("Sep-Apr-Jun-Nov = 30")**: Instantly tag `30` vs `31` beside every month row before reading clue 1—IBPS routinely hides a month-day parity clue in line 3.
- **GAP rule for seating/floors**: `"n persons sit between A and B"` or `"n floors between"` means $n$ empty slots; `"A is (n+1)-th above/to the right of B"` = exact same spacing.
- **4-minute bailout rule**: If a puzzle produces zero eliminations after 4 minutes of grid setup, mark and jump to the next set cleanly.

## Related notes

- [[Syllogism Inequalities Coding and Input Output]]
- [[Blood Relations Directions Ranking and Series]]
- [[Data Sufficiency and Critical Reasoning]]
- [[Reading Comprehension and Cloze Test]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (`2025`, RRB PO / Scale-II Reasoning Memory-Based, Q12–Q16)**: Seven persons (`A`–`G`) across 7 designations (`Peon` to `CEO`) who bought 7 books (`Macbeth`, `Inferno`, `Rebecca`, `Othello`, `Persuasion`, `Ivanhoe`, `Matilda`) ([Adda247 2025 Memory-Based PDF](https://www.adda247.com/jobs/wp-content/uploads/2025/12/29175000/IBPS-RRB-PO-Mains-2025-Memory-Based-Paper.pdf)).
- **PYQ (`2025`, IBPS RRB Scale-II Exam Analysis, Dec 28, 2025)**: Four 5-question puzzle sets asked: Days + Book Launch (5 Qs), Date & Month 3×2 + Variable (5 Qs), Circular Seating + Fruit Variable (5 Qs), and Uncertain Seating Arrangement (5 Qs) ([BankersAdda Analysis](https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/)).
- **Expected (`P1-2.1`)**: Multi-variable Circular Seating (`8` persons, `4` facing inside / `4` outside, paired with bank/city attributes) with Data Sufficiency style twist in 1–2 questions.

> [!summary] Quick revision
> - Puzzles + Seating represent **~50% of Reasoning (20/40 marks)** in Scale-II (estimate from Dec 2025 analysis).
> - Always clear non-puzzle speed questions in the first **10–12 minutes**, leaving **18–20 minutes** for 2–3 high-confidence puzzle sets.
> - Split into **at most 2 parallel columns** on an either-or clue; park 3+ branch clues as symbolic shorthand.
> - Check direction of "senior/junior", "immediate right/left (in vs out)", and "same flat vs any flat" before filling the final grid.
> - Enforce a hard **4-minute bailout timer** on stalled grids—never sink 10 minutes into one 5-mark set.
