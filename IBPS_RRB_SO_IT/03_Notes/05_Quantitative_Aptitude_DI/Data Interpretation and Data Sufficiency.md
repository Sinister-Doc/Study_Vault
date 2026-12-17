---
title: Data Interpretation and Data Sufficiency
syllabus_refs: [P1-6.2]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources: [https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/, https://www.adda247.com/jobs/wp-content/uploads/2025/12/29175000/IBPS-RRB-PO-Mains-2025-Memory-Based-Paper.pdf, https://www.oliveboard.in/ibps-rrb-it-officer-syllabus/]
priority: high
---

# Data Interpretation and Data Sufficiency

> [!exam-focus]
> **How this topic is tested**: Data Interpretation (`15–18` Qs across `3` sets of `5` Qs) is the single highest-weightage block of Quantitative Aptitude & DI (`40` Qs / `40` Marks / `30` min). In the 28 Dec 2025 IBPS RRB Officer Scale-II exam, IBPS asked a Bar Graph + Table combo, a Double Pie Chart (Fiction vs Non-Fiction books), and an Arithmetic Caselet DI (estimate derived from BankersAdda analysis). Expect variable-based percentage/ratio tables (`x%`, `2x%`) and 2-statement Data Sufficiency.

## Core explanation

### 1. Pre-Solve Master Table Rule (30-Second Extraction)
In Scale-II DI, every question inside a 5-question set reuses the **same derived counts** (`Male = Total - Female`, `Non-Fiction = Total - Fiction`, `Veg - Non-Veg = 36`). Spending 45 seconds upfront to build a single clean 4-row master table saves 3–4 minutes of repeated subtraction across Questions 1–5!
- **Double-Chart Variable Solve (`x%`, `y%`)**: Sum all slices of Pie Chart 1 to $100\%$ first (`x + 2x + 25 + 45 = 100 \implies 3x = 30 \implies x = 10\%`) before reading Q1!
- **Difference-and-Sum Pair (`Veg - Non-Veg = D` and `Veg + Non-Veg = T`)**: Instantly find $A = (T + D)/2$ and $B = (T - D)/2$ rather than writing two-variable equations for each row.

### 2. Percentage, Ratio & Degree Shortcuts
- **Pie chart degree to %**: $360^\circ = 100\% \implies 18^\circ = 5\%$, $3.6^\circ = 1\%$. Never multiply by $\frac{100}{360}$ clumsily—divide degrees by $3.6$ or convert $18^\circ$ blocks!
- **Percentage "more/less than" direction trap**:
  - `"A is what % of B?"` $\implies \frac{A}{B} \times 100$
  - `"A is what % MORE/LESS than B?"` $\implies \frac{|A - B|}{B} \times 100$ (denominator is **always the entity right after `than` / `of`**!).
- **Average-change / Weighted Shortcut**: When comparing averages across `A, B, C` vs `D`, subtract a convenient round base (`500`) from every column and average only the small deviations.

### 3. Caselet DI & Quantitative Data Sufficiency
- **Caselet DI**: Identify the structure in 20 seconds: **Venn Diagram** (`only A`, `both`, `neither`), **Table Matrix** (`3 banks × 2 genders`), or **Arithmetic Formula Caselet** (`Speed-Time-Distance`, `Profit-Loss`, `SI/CI`). Do Venn/Matrix caselets immediately; skip wordy multi-tier probability caselets unless time remains.
- **Quantitative Data Sufficiency**: You do **NOT** need to compute the final decimal number—stop the moment you confirm an equation has a **unique positive solution** (`1 linear equation in 1 variable` or `2 independent linear equations in 2 variables`). Watch out for quadratic ambiguity ($x^2 = 25 \implies x = \pm 5$ unless $x > 0$ is guaranteed) and ratio-without-total traps!

| DI Set Type | Dec 2025 Appearance | First 45-Second Action | High-Risk Mistake |
|---|---|---|---|
| **Double Pie / Missing Variable** | Double Pie (`Fiction + Non-Fiction = 1500`, `Fiction = 1000`) | Solve `sum = 100%` for `x`, `y`; populate `Total`, `Cat 1`, `Cat 2` table | Mixing % base of Pie 1 (`1500`) with Pie 2 (`1000`) |
| **Bar/Line + Table Combo** | Total Orders Bar + `% Non-Veg` Table (`|Veg - NonVeg| = 36`) | Compute exact `Total Non-Veg` from `Total` & difference first, then fill rows | Reading `10%` of *row total* instead of *10% of total non-veg across all 4 restaurants* |
| **Arithmetic / Venn Caselet** | 5 Qs in Dec 2025 | Sketch 3-circle Venn (`a,b,c` exclusive regions) or `Row × Col` grid | Double-counting `"A and B"` instead of `"only A and B"` |
| **Quant Data Sufficiency** | 2–3 Qs common in Scale-II | Test Statement I alone, wipe memory, test Statement II alone | Assuming variables are positive integers when unstated |

```mermaid
flowchart TD
  DI["Open 5-Q DI Set"] --> T["Read Note and Headings First (15 sec)"]
  T --> V{"Variable x% or Two Charts?"}
  V -- "Yes" --> S["Solve Sum=100% and Base Totals"]
  V -- "No" --> M["Build Master Row-Col Table (45 sec)"]
  S --> M
  M --> A["Answer 5 Qs (Ratio / % More-Less / Avg)"]
  A --> C["Check Base ('than B' = Denominator B)"]
```

The DI workflow prevents the two costliest errors in Scale-II papers: misreading the `"Note"` below a graph (which often swaps the base total or specifies a hidden difference like `36`) and calculating individual cells five separate times instead of populating one master table upfront.

## Mnemonics

- **"`THAN` goes DOWN"**: In `"X is what % more/less than Y?"`, whatever follows **THAN** (`Y`) always goes in the denominator (`|X - Y| / Y × 100`).
- **`3.6° = 1%`**: Divide any pie-chart degree by `3.6` (`36° = 10%`, `54° = 15%`, `72° = 20%`, `90° = 25%`, `108° = 30%`).
- **Two-Base Check**: In Double-Pie or Bar+Table combos, circle the two `Total` numbers (`1500` vs `1000`) before touching a single percentage.

## Related notes

- [[Speed Maths Approximation Series and Quadratics]]
- [[Core Commercial Arithmetic]]
- [[Applied Arithmetic Mensuration and Probability]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (`2025`, IBPS RRB PO / Scale-II Quant Memory-Based, Q7–Q12 & Q13–Q18)**: Double Pie Chart on Fiction (`1000`) and Total Fiction+Non-Fiction (`1500`) across sellers `A`–`D` (`x%`, `2x%`, `25%`, `45%`) AND Bar Graph + Table combo on Veg/Non-Veg restaurant orders (`|Veg - NonVeg| = 36`) ([Adda247 2025 Memory-Based PDF](https://www.adda247.com/jobs/wp-content/uploads/2025/12/29175000/IBPS-RRB-PO-Mains-2025-Memory-Based-Paper.pdf)).
- **PYQ (`2025`, IBPS RRB Scale-II Exam Analysis, Dec 28, 2025)**: Bar Graph (`5` Qs), Double Pie Chart (`5` Qs), Caselet DI (`5` Qs) = `15/40` marks ([BankersAdda Analysis](https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/)).
- **Expected (`P1-6.2`)**: Missing-data Tabular DI paired with Profit/Loss or Boat-Stream variables + 3-set Venn Caselet.

> [!summary] Quick revision
> - DI supplies **15–18 out of 40 marks** in Scale-II Quant (`~37.5–45%`, estimate from Dec 2025 analysis).
> - Always read **headings, units, and the `Note:` line** before calculating; build one 45-second Master Table per set.
> - `"What % more/less than Y"` always puts **`Y` in the denominator**; `"What % of Y"` also puts `Y` in the denominator.
> - Convert pie degrees instantly via `18° = 5%` (`3.6° = 1%`).
> - In Quant Data Sufficiency, stop once uniqueness is proven; watch for `±` roots and missing positive-integer constraints.
