---
title: Core Commercial Arithmetic
syllabus_refs: [P1-6.3]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources: [https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/, https://www.oliveboard.in/ibps-rrb-it-officer-syllabus/, https://www.adda247.com/jobs/wp-content/uploads/2025/12/29175000/IBPS-RRB-PO-Mains-2025-Memory-Based-Paper.pdf]
priority: high
---

# Core Commercial Arithmetic

> [!exam-focus]
> **How this topic is tested**: Arithmetic word problems accounted for `10` out of `40` questions in the 28 Dec 2025 IBPS RRB Officer Scale-II exam (estimate derived from BankersAdda analysis: Ages, Mixture & Alligation, Boat & Stream, Compound Interest, Mensuration, Profit-Loss-Discount, Time & Work, Partnership). Plus commercial arithmetic powers Caselet DI and Data Sufficiency! Target 6–8 high-confidence word problems in the middle/final 8 minutes of the 30-min Quant slot.

## Core explanation

Commercial arithmetic problems in Scale-II are deliberately multi-step (e.g., combining Partnership with a variable months exit, or Profit-Loss markup with double discount and dishonest-weight cheat). Using **ratio-multiplier blocks (`100` or LCM units)** instead of clumsy $x$-algebra cuts solving time in half.

### 1. Percentages & Successive Change
- **Successive % change** of $a\%$ and $b\%$: $\text{Net} = a + b + \frac{ab}{100}$ (negative sign for decrease/discount).
- **Price-Consumption inverse rule**: If price rises by $\frac{p}{q}$ (e.g. $+25\% = +\frac{1}{4}$), reduce consumption by $\frac{p}{p+q}$ ($-\frac{1}{5} = -20\%$) to keep expenditure constant.

### 2. Profit, Loss, Discount & Dishonest Dealer
- **Anchor rule**: Profit/Loss % is **always on Cost Price (`CP`)** unless explicitly stated on `SP`; Discount % is **always on Marked Price (`MP`)**.
- **Golden MP–CP ratio**: $\frac{\text{MP}}{\text{CP}} = \frac{100 + \text{Profit}\%}{100 - \text{Discount}\%}$.
- **Dishonest dealer**: Multiply actual price-ratio $\times$ weight-ratio (`CP` = weight given, `SP` = weight claimed!). Example: sells at CP using `800g` instead of `1000g` $\implies \frac{\text{SP}}{\text{CP}} = \frac{1000}{800} = 1.25 \implies 25\%$ profit (NOT $20\%$!).

### 3. Ratio, Ages, Averages & Partnership
- **Ages**: The **age difference between two people stays constant forever**! Balance ratio differences (`A:B` now vs `A:B` 6 yrs later) rather than solving two linear equations.
- **Weighted Average / Replacement**: When one member of weight $w_{\text{old}}$ leaves a group of size $N$ and a new member shifts average by $+\Delta$, then $w_{\text{new}} = w_{\text{old}} + N \cdot \Delta$.
- **Partnership**: $\text{Profit share} \propto \text{Capital} \times \text{Active Months}$. Split multi-phase investments into $\sum (C_i \cdot t_i)$ per partner; separate working-partner salary/commission **before** distributing remaining profit in capital-time ratio.

### 4. Simple Interest (SI) & Compound Interest (CI)
- **SI**: $\text{SI} = \frac{P \cdot R \cdot T}{100}$.
- **CI (Effective 2-yr rate)**: $R_{\text{eff}} = 2R + \frac{R^2}{100}$ (e.g., $10\%$ for 2 yrs $= 21\%$; $20\%$ for 2 yrs $= 44\%$).
- **CI − SI Difference**:
  - **2 years**: $D_2 = P \left(\frac{R}{100}\right)^2$
  - **3 years**: $D_3 = P \left(\frac{R}{100}\right)^2 \left(3 + \frac{R}{100}\right)$
- **Compound growth factor**: For half-yearly compounding, halve $R$ ($R/2$) and double $T$ ($2T$); for quarterly, $R/4$ and $4T$.

| Topic | Master Formula / Ratio | Frequent Scale-II Mistake |
|---|---|---|
| **MP – CP – Discount** | $\text{MP}/\text{CP} = (100+P\%)/(100-D\%)$ | Computing profit % on SP or applying discount on CP |
| **Dishonest Weight** | $\text{Gain factor} = (\text{Claimed wt})/(\text{Actual wt})$ | Putting `800` in the numerator (`20%`) instead of denominator (`25%`) |
| **2-Yr CI – SI Diff** | $D_2 = P(R/100)^2$ | Forgetting the extra `(3 + R/100)` term in 3-year difference |
| **Partnership** | Profit ratio $= \sum (C_i \times t_i)$ | Using total duration $T$ for an entry/withdrawal instead of remaining months |
| **Ages / Avg** | $\Delta\text{Age} = \text{constant}$; $w_{\text{new}} = w_{\text{old}} + N\Delta$ | Multiplying wrong group size when someone joins (`N+1`) vs replaces (`N`) |

```mermaid
flowchart LR
  P["Cost Price (CP)"] -->|"+Markup %"| M["Marked Price (MP)"]
  M -->|"-Discount %"| S["Selling Price (SP)"]
  P -->|"+Profit% or -Loss%"| S
  S --> R["Ratio: MP/CP = (100+P)/(100-D)"]
```

The pricing triangle diagram connects Cost Price, Marked Price, and Selling Price cleanly: whenever an exam question gives markup and discount—or profit target and discount—bypass algebra by jumping straight to the direct $\text{MP}/\text{CP} = (100+P)/(100-D)$ ratio.

## Mnemonics

- **"`MP` over `CP` = Gain over Paid"**: $\frac{\text{MP}}{\text{CP}} = \frac{100 + \text{Profit}\%}{100 - \text{Discount}\%}$ (`+` on top, `-` on bottom!).
- **CI 2-Yr "Double plus Square/100"**: For `R%` over 2 years, total CI% = `2R + R²/100` (so `5% -> 10.25%`, `10% -> 21%`, `15% -> 32.25%`, `20% -> 44%`).
- **Dishonest Dealer = "Put Real Cost on Bottom"**: You only *pay* for the grams you actually give (`800g`), so `800` is the CP base!

## Related notes

- [[Speed Maths Approximation Series and Quadratics]]
- [[Data Interpretation and Data Sufficiency]]
- [[Applied Arithmetic Mensuration and Probability]]
- [[Reading Comprehension and Cloze Test]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (`2025`, IBPS RRB PO / Scale-II Quant Memory-Based, Boys/Girls Weighted Average)**: Total `30` students, average weight `48.6` kg; ratio of boys' avg to girls' avg `6:5`, difference `9` kg -> `54` kg and `45` kg -> number of girls `= 18` ([Adda247 2025 Memory-Based PDF](https://www.adda247.com/jobs/wp-content/uploads/2025/12/29175000/IBPS-RRB-PO-Mains-2025-Memory-Based-Paper.pdf)).
- **PYQ (`2025`, IBPS RRB Scale-II Exam Analysis, Dec 28, 2025)**: Arithmetic (`10` Qs) explicitly tested Ages, Compound Interest, Profit/Loss/Discount, and Partnership ([BankersAdda Analysis](https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/)).
- **Expected (`P1-6.3`)**: Multi-scheme SI vs CI investment split (`₹P` split between Scheme A at CI for 2 yrs and Scheme B at SI for 3 yrs) and Partnership with staggered capital additions.

> [!summary] Quick revision
> - Net % change for two steps $a\%, b\%$: $a + b + ab/100$.
> - Golden Pricing Ratio: $\text{MP}/\text{CP} = (100 + P\%)/(100 - D\%)$.
> - Dishonest Weight: $\text{Effective Gain} = (\text{Claimed Weight} / \text{Actual Weight}) \times (\text{SP}/\text{CP}) - 1$.
> - CI − SI Diff: 2 yrs $= P(R/100)^2$; 3 yrs $= P(R/100)^2(3 + R/100)$.
> - Age difference between two individuals never changes; balance ratio units instead of writing $x, y$ equations.
