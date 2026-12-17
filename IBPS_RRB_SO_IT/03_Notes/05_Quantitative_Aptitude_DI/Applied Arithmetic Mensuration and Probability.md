---
title: Applied Arithmetic Mensuration and Probability
syllabus_refs: [P1-6.4]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources: [https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/, https://www.oliveboard.in/ibps-rrb-it-officer-syllabus/, https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus]
priority: normal
---

# Applied Arithmetic Mensuration and Probability

> [!exam-focus]
> **How this topic is tested**: Applied arithmetic topics—specifically **Mixture & Alligation, Boat & Stream, Time & Work, and Mensuration**—appeared directly inside the 10-question Arithmetic block of the 28 Dec 2025 IBPS RRB Officer Scale-II exam, alongside **Probability and Permutation & Combination** in standard Scale-II Quantitative Aptitude (estimate derived from BankersAdda analysis and Oliveboard/ixamBee syllabus).

## Core explanation

### 1. Time & Work, Wages & Pipes/Cisterns
Use the **LCM Total-Work Method** (avoid $1/x$ fractions!): if `A` takes 12 days and `B` takes 15 days, set $\text{Total Work} = \text{LCM}(12, 15) = 60$ units, so efficiencies are $A = 5$, $B = 4$ units/day.
- **Chain Rule**: $\frac{M_1 \cdot D_1 \cdot H_1}{W_1} = \frac{M_2 \cdot D_2 \cdot H_2}{W_2}$ (add efficiency factor $E_1, E_2$ if men/women efficiencies differ).
- **Wages**: Always distributed in the ratio of **actual work done** (not efficiency alone, unless everyone worked equal days!).
- **Pipes & Cisterns**: Assign **negative efficiency** to outlet/leak pipes; watch for alternate-hour opening (`cycle of 2 hrs` stops once tank hits full on an inlet turn!).

### 2. Time, Speed, Distance (TSD), Trains & Boats/Streams
- **Unit conversion**: $\text{km/h} \times \frac{5}{18} = \text{m/s}$; $\text{m/s} \times \frac{18}{5} = \text{km/h}$.
- **Average speed** (equal distances at speeds $u, v$): $\frac{2uv}{u+v}$ (never $\frac{u+v}{2}$ unless times are equal!).
- **Trains**: Crossing a pole/man = $L_{\text{train}}$; crossing a platform/bridge = $L_{\text{train}} + L_{\text{platform}}$. Relative speed = $S_1 + S_2$ (opposite) vs $|S_1 - S_2|$ (same direction).
- **Boats & Streams**: With still-water speed $B$ and stream speed $W$: Downstream $D = B + W$, Upstream $U = B - W$, hence $B = \frac{D + U}{2}$ and $W = \frac{D - U}{2}$.

### 3. Mixture & Alligation (and Replacement)
- **Alligation Cross**: Mixing cheaper $C$ and dearer $D$ to get mean $M$ gives quantity ratio $\frac{Q_C}{Q_D} = \frac{D - M}{M - C}$ (make sure $C, M, D$ share identical units—all cost, all `% milk`, or all `% gain`!).
- **Repeated replacement**: Starting with $V$ litres of pure liquid, if $x$ litres are drawn and replaced with water $n$ times, pure liquid left = $V \left(1 - \frac{x}{V}\right)^n$.

### 4. Mensuration (2D & 3D Must-Know Formulas) & P&C / Probability

| Shape / Concept | Perimeter / Surface Area | Area / Volume |
|---|---|---|
| **Circle / Sector** | $C = 2\pi r$ | Area $= \pi r^2$; Sector $= \frac{\theta}{360^\circ}\pi r^2$ |
| **Equilateral Triangle** | $3a$ | $\frac{\sqrt{3}}{4} a^2$ (height $= \frac{\sqrt{3}}{2}a$) |
| **Right Cylinder** | CSA $= 2\pi r h$; TSA $= 2\pi r(r + h)$ | Volume $= \pi r^2 h$ |
| **Right Cone** | CSA $= \pi r l$ ($l=\sqrt{r^2+h^2}$); TSA $= \pi r(l+r)$ | Volume $= \frac{1}{3}\pi r^2 h$ |
| **Sphere / Hemisphere** | Sphere $= 4\pi r^2$; Hemi CSA $= 2\pi r^2$, TSA $= 3\pi r^2$ | Sphere $= \frac{4}{3}\pi r^3$; Hemi $= \frac{2}{3}\pi r^3$ |
| **Permutation / Combination** | $^nP_r = \frac{n!}{(n-r)!}$ (order matters); Circular $= (n-1)!$ | $^nC_r = \frac{n!}{r!(n-r)!}$ (selection; $^nC_r = ^nC_{n-r}$) |
| **Probability** | $P(E) = \frac{\text{Favourable}}{\text{Total}}$; $P(\text{at least one}) = 1 - P(\text{none})$ | Independent: $P(A \cap B) = P(A)\cdot P(B)$ |

```mermaid
flowchart LR
  C["Cheaper Quantity (C)"] --> M["Mean (M)"]
  D["Dearer Quantity (D)"] --> M
  M --> R1["Cheaper Share = D - M"]
  M --> R2["Dearer Share = M - C"]
```

The Alligation cross diagram ensures quantities end up under the correct ingredient: subtracting the mean $M$ from the dearer value $D$ yields the share of the cheaper ingredient, while $M - C$ yields the share of the dearer ingredient, preventing inverted ratios in alloy, milk-water, and average-speed problems.

## Mnemonics

- **`5/18` vs `18/5`**: Converting **km/h -> m/s** shrinks the number (`× 5/18`); **m/s -> km/h** enlarges it (`× 18/5`).
- **`AT LEAST ONE = 1 - NONE`**: In probability (`at least 1 defective` or `at least 1 red ball`), computing `1 - P(none)` takes 1 step instead of 3–4 separate cases.
- **Hemisphere TSA = `3` $\pi r^2$**: Remember the flat circular cap adds $1\pi r^2$ onto the $2\pi r^2$ curved shell (`2 + 1 = 3`)!

## Related notes

- [[Speed Maths Approximation Series and Quadratics]]
- [[Data Interpretation and Data Sufficiency]]
- [[Core Commercial Arithmetic]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (`2025`, IBPS RRB Scale-II Exam Analysis, Dec 28, 2025)**: Arithmetic section explicitly included **Mixture & Alligation, Boat & Stream, Mensuration, and Time & Work** ([BankersAdda Analysis](https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/)).
- **Expected (`P1-6.4`)**: Repeated milk-water replacement (`40L`, `4L` replaced twice -> $40 \times (0.9)^2 = 32.4L$); cylinder melted/recast into cones/spheres ($V_1 = V_2$); and bag ball-drawing `"at least one"` probability.

> [!summary] Quick revision
> - Time & Work: take **LCM of days** as total work; pay wages by **work completed**, not daily rate alone.
> - Equal-distance average speed $= \frac{2uv}{u+v}$; Boat speed $B = \frac{D+U}{2}$, Stream $W = \frac{D-U}{2}$.
> - Repeated dilution remaining pure quantity $= V(1 - x/V)^n$.
> - Mensuration: Cone vol $= \frac{1}{3}\pi r^2 h$; Sphere vol $= \frac{4}{3}\pi r^3$; Hemisphere TSA $= 3\pi r^2$.
> - Probability `"at least one"` $= 1 - P(\text{none})$; Circular permutations $= (n-1)!$.
