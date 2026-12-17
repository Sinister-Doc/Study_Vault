---
title: Speed Maths Approximation Series and Quadratics
syllabus_refs: [P1-6.1]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources: [https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/, https://www.adda247.com/jobs/wp-content/uploads/2025/12/29175000/IBPS-RRB-PO-Mains-2025-Memory-Based-Paper.pdf, https://www.youtube.com/watch?v=CafQFjVTCkc]
priority: high
---

# Speed Maths Approximation Series and Quadratics

> [!exam-focus]
> **How this topic is tested**: Approximation (`5` Qs), Wrong/Missing Number Series (`5` Qs), and Quadratic Equations (`5` Qs) together formed **15 out of 40 marks** in the 28 Dec 2025 IBPS RRB Officer Scale-II Quantitative Aptitude exam (estimate derived from BankersAdda analysis). As recommended in Smartkeeda's 30-minute Quant split, clearing this 10–15 mark speed block in the **first 6–8 minutes** locks sectional cut-off early before touching DI and Arithmetic.

## Core explanation

### 1. Approximation & Fraction-Percentage Equivalents
Round decimals to nearest clean integers only when adjacent options are separated by $\ge 2\%$ (`24.98% of 799.8` -> $\frac{1}{4} \times 800 = 200$). Apply strict **VBODMAS** (Vinculum → Brackets → Of → Division → Multiplication → Addition → Subtraction). Memorizing fraction equivalents eliminates slow multiplications:

| Fraction | Percentage | Fraction | Percentage | Fraction | Percentage |
|---|---|---|---|---|---|
| $1/6$ | $16.67\%$ ($16\frac{2}{3}\%$) | $1/7$ | $14.28\%$ | $1/8$ | $12.5\%$ |
| $1/9$ | $11.11\%$ | $1/11$ | $9.09\%$ | $1/12$ | $8.33\%$ |
| $3/8$ | $37.5\%$ | $5/8$ | $62.5\%$ | $7/8$ | $87.5\%$ |
| $2/7$ | $28.57\%$ | $4/7$ | $57.14\%$ | $5/6$ | $83.33\%$ |

### 2. Missing & Wrong Number Series
In Scale-II / PO Mains, **Wrong Number Series** appears more frequently than Missing Number Series (e.g., 5 Wrong Number Series questions in Dec 2025). Check slope first:
- **Gradual growth ($< 2\times$ per step)**: Compute first difference $\Delta_1$ and second difference $\Delta_2$. Look for primes (`2,3,5,7,11,13`), squares/cubes (`n^2 \pm 1`, `n^3 \pm n`), or alternating `+/-`.
- **Steep growth ($\ge 2\times$ per step)** or **drop-then-rise** (`96, 48, 72, 180, 630`): Test half-step or integer multipliers: $\times 0.5, \times 1.5, \times 2.5, \times 3.5$ or $\times n \pm k$!
- **Wrong-number diagnostic**: In a 6-term series, **two consecutive faulty differences** pinpoint the **shared term between them** as the wrong number; if the *first* or *last* difference alone breaks the rule, check the **boundary term** (`term 1` or `term 6`).

### 3. Quadratic Equations (Sign Method + Coefficient Trick)
For $a x^2 + b x + c = 0$:
1. Determine root signs **instantly** from $(b, c)$ when $a > 0$:
   - `+b, +c` $\implies$ both roots `(- , -)`
   - `-b, +c` $\implies$ both roots `(+, +)`
   - `+b, -c` $\implies$ larger magnitude root is `-`, smaller `+` `( -big, +small )`
   - `-b, -c` $\implies$ larger magnitude root is `+`, smaller `-` `( +big, -small )`
   - *Shortcut*: If $x$ has `(+, +)` and $y$ has `(-, -)`, answer is **$x > y$ in 2 seconds** without factoring!
2. If $c$ is negative for **both** $x$ and $y$ equations (each has one `+` and one `-` root), **relationship cannot be established (`x = y` or CND)** immediately whenever the `+` root of one exceeds the `-` root of the other and vice versa (nearly always CND unless equal!).
3. **Never divide** by leading coefficients $a_1, a_2$ into fractions; instead **cross-multiply** $x$'s raw factors by $a_2$ and $y$'s raw factors by $a_1$.

```mermaid
flowchart LR
  Q["Scan 40 Quant Qs (Min 0-6)"] --> S1["Quadratic Sign Check First"]
  S1 --> S2["Approximation (VBODMAS + Fraction Table)"]
  S2 --> S3["Number Series (Slope Check)"]
  S3 -- "Gradual <2x" --> D1["Take 1st and 2nd Differences"]
  S3 -- "Steep or 0.5x dip" --> D2["Test x0.5, x1.5, x2.5 or xN +/- K"]
```

The decision path shows the exact first-6-minute sweep order in Quant: Quadratics go first because sign shortcuts solve 1–2 questions on sight, followed by Fraction-based Approximation, and finally Number Series branched immediately by step slope (`difference` vs `multiplier`) so no time is wasted guessing wrong patterns.

## Mnemonics

- **`+c` = Same Sign, `-c` = Opposite Signs** in $ax^2 + bx + c = 0$: When $c > 0$, both roots copy the **opposite** sign of $b$; when $c < 0$, signs are mixed and the **larger root** takes the opposite sign of $b$.
- **Both `c < 0` -> Check for CND**: Two mixed-sign quadratics (`+,-` vs `+,-`) almost always yield `No relation / CND` (`+root_x > -root_y` and `-root_x < +root_y`).
- **`0.5` Dip Signal**: Whenever term 2 is half of term 1 (`96 -> 48 -> 72`), the series multiplier immediately begins at $\times 0.5, \times 1.5, \times 2.5, \times 3.5$.

## Related notes

- [[Data Interpretation and Data Sufficiency]]
- [[Core Commercial Arithmetic]]
- [[Applied Arithmetic Mensuration and Probability]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (`2025`, IBPS RRB PO / Scale-II Quant Memory-Based, Q1–Q6)**: `7, ?, 34, 70, 142, 286` (×2+2 pattern -> missing 16); `96, 48, 72, 180, ?, 2835` (×0.5, ×1.5, ×2.5, ×3.5 -> 630); `12, 133, 214, 263, ?, 297` (+11², +9², +7², +5² -> 288) ([Adda247 2025 Memory-Based PDF](https://www.adda247.com/jobs/wp-content/uploads/2025/12/29175000/IBPS-RRB-PO-Mains-2025-Memory-Based-Paper.pdf)).
- **PYQ (`2025`, IBPS RRB Scale-II Exam Analysis, Dec 28, 2025)**: Approximation (`5` Qs), Wrong Number Series (`5` Qs), and Quadratic Equations (`5` Qs) ([BankersAdda Analysis](https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/)).
- **Expected (`P1-6.1`)**: Wrong Number Series using cube/prime-difference offsets + Quadratic Quantity I vs Quantity II comparisons with decimal or large constant terms.

> [!summary] Quick revision
> - Approximation + Number Series + Quadratics represent **~15/40 marks** (`37.5%` of Quant) in recent Scale-II exams (estimate from Dec 2025 analysis).
> - Memorize `1/6 = 16.67%`, `1/7 = 14.28%`, `1/8 = 12.5%`, `1/9 = 11.11%`, `1/11 = 9.09%`, `1/12 = 8.33%`.
> - In Quadratic Comparisons, cross-multiply by opposite $a$ coefficients instead of dividing into messy fractions.
> - In Wrong Number Series, two consecutive broken gaps isolate the **shared middle term**; one broken edge gap signals term 1 or term N.
> - Target **10–13 accurate marks** from Speed Maths in the first **6–8 minutes** before moving to DI.
