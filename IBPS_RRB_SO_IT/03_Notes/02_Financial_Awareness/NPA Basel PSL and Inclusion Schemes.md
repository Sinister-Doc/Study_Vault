---
title: NPA Basel PSL and Inclusion Schemes
syllabus_refs: [P1-3.5]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources:
  - https://www.rbi.org.in/scripts/FS_Notification.aspx?Id=12799&Mode=0&fn=2754
  - https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12875
  - https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=62190
  - https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=159222&lang=1&reg=3
  - https://www.pib.gov.in/PressReleasePage.aspx?PRID=2334976&lang=1&reg=3
  - https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13523
priority: high
---

# NPA Basel PSL and Inclusion Schemes

> [!exam-focus]
> **Weightage & Trend**: Estimate derived from 2019–2025 IBPS RRB Scale-II GBO and RRB PO/Clerk Mains analyses: Expect **8–11 questions** total—making `P1-3.5` one of the single highest-scoring units because **Government & Rural Schemes (~8/40 marks)** and **NPA/Basel/PSL** appear in every Scale-II paper.
> **Question Styles**: Exact **RRB PSL targets** (**75% ANBC**, **15% Weaker Sections**, **10% SMF**), SMA day brackets (`0/31/61/90`), Basel III ratios (`9%`, `11.5%`, `LCR`, `NSFR`, D-SIB CET1 surcharges), SARFAESI exclusion (`agri land`), and exact scheme thresholds (`PMJJBY ₹436`, `PMSBY ₹20`, `MUDRA Tarun Plus ₹20L`, `MSE collateral-free ₹20L`, `PMEGP SC/ST margin`).
> **Typical Traps**: Applying SCBs' **40% PSL / 12% Weaker Sections** to **RRBs** (RRBs must hit **75% total / 15% Weaker Sections**); quoting SFBs' old **75%** PSL instead of the reduced **60%** effective FY 2025–26; quoting Basel III's global **8% CRAR** instead of India's **9% (11.5% with CCB)**; quoting old **₹10 lakh** MSE collateral-free limit instead of **₹20 lakh** effective **1 April 2026**.

## Core explanation

### 1. Asset Classification (IRAC), SMA Stages & NPA Recovery

Under RBI's Income Recognition and Asset Classification (IRAC) norms, a loan becomes a **Non-Performing Asset (NPA)** when interest and/or principal remains **overdue for more than 90 days**. *(Agricultural exception: a crop loan turns NPA if overdue for **two crop seasons** for short-duration crops or **one crop season** for long-duration crops).* Before day 90, banks track early stress via **Special Mention Accounts (SMA)**:
- **SMA-0**: Principal or interest overdue for **1–30 days**.
- **SMA-1**: Overdue for **31–60 days**.
- **SMA-2**: Overdue for **61–90 days** (immediately precedes NPA classification).

Once classified as NPA, an account moves through three progressively severe provisioning tiers:

| NPA Category | Duration as NPA | Minimum Standard Provisioning (Secured / Unsecured) |
|---|---|---|
| **Sub-standard Asset** | NPA for **$\le 12$ months** | **15%** on secured exposure; **25%** on unsecured exposure |
| **Doubtful Asset (D1 / D2 / D3)** | Remained sub-standard for **$> 12$ months** | **D1** (up to 1 yr): **25%** secured; **D2** (1–3 yrs): **40%** secured; **D3** (>3 yrs): **100%** secured (**100%** on unsecured portion across all D1–D3) |
| **Loss Asset** | Uncollectible, identified by bank/auditor/RBI | **100%** provisioning or write-off |

*(System Health: SCB GNPA fell to a multi-decadal low of **2.2%** and NNPA **0.5%** in Sep 2025 per Economic Survey 2025–26; **PSBs** improved further to **1.69% GNPA** and **0.33% NNPA** with **95% PCR** as of 30 Sep 2026).*

**Major NPA Resolution & Recovery Frameworks**:
1. **SARFAESI Act, 2002**: Empowers secured creditors to seize and auction collateral **without court intervention** after issuing a **60-day demand notice** under **Section 13(2)**. *Critical Exam Exclusions*: Does **NOT** apply to **agricultural land**, loans **$\le$ ₹1 lakh**, or cases where remaining due is **$< 20\%$** of principal + interest.
2. **Debt Recovery Tribunals (DRTs)**: Created under RDDBFI Act 1993 for claims **$\ge$ ₹20 lakh** (raised from ₹10L in 2018); appeals go to **DRAT**.
3. **Lok Adalats**: Statutory settlement forums for bank disputes **up to ₹20 lakh** (zero court fee; non-appealable award).
4. **Insolvency and Bankruptcy Code (IBC), 2016**: Unified resolution framework regulated by **IBBI**; minimum corporate default trigger = **₹1 crore** (raised from ₹1L in 2020 — *2020 PYQ Q29*); resolution window **180 + 90 = 270 days** (outer legal cap **330 days**); **IBC (Amendment) Act, 2026** introduced Creditor-Initiated Insolvency Resolution Process (**CIIRP**), group, and cross-border insolvency.
5. **ARCs, NARCL & IDRCL**: **Asset Reconstruction Companies** require min **₹300 crore** NOF. **NARCL** (*National Asset Reconstruction Co. Ltd.*, 51% PSB-owned "bad bank") acquires legacy NPAs $\ge$ ₹500 crore via **15% cash + 85% Security Receipts** (backed by ₹30,600 cr GoI guarantee), while **IDRCL** handles turnaround/resolution.
6. **Wilful Defaulters (Draft Dec 2, 2026)**: RBI proposed doubling the wilful/large defaulter classification threshold from **₹25 lakh** (unchanged since 1999) to **₹50 lakh** prospectively from **1 April 2027**, replacing the two-committee model with a single Competent Authority.

### 2. Basel Norms (I, II, III), D-SIBs & PCA Framework

Issued by the **Basel Committee on Banking Supervision (BCBS)** hosted by the **Bank for International Settlements (BIS, Basel)**, the three Basel accords evolved from simple credit-risk weights (**Basel I, 1988**, 8% CRAR) to a **Three-Pillar Architecture** (**Basel II, 2004**: Pillar 1 Minimum Capital for **Credit, Market, and Operational Risk** [*asked Dec 2025!*], Pillar 2 Supervisory Review, Pillar 3 Market Discipline) and post-2008 quality/liquidity buffers (**Basel III, 2010**).

**India (RBI) vs Basel III Global Minimums (% of Risk-Weighted Assets — RWAs)**:

| Capital / Liquidity Metric | Global Basel III Minimum | RBI India Requirement | Exam Notes & 2026 Updates |
|---|---|---|---|
| **Common Equity Tier 1 (CET1)** | 4.5% | **5.5%** | Highest-quality going-concern capital (equity + reserves). |
| **Additional Tier 1 (AT1)** | 1.5% | **1.5%** | Perpetual bonds with loss-absorption write-down/equity conversion triggers. |
| **Minimum Tier 1 Capital** | 6.0% | **7.0%** | `CET1 + AT1`. |
| **Tier 2 Capital** | 2.0% | **2.0%** | Gone-concern capital (subordinated debt, general provisions, revaluation reserves). |
| **Minimum Total CRAR** | 8.0% | **9.0%** | `Tier 1 + Tier 2`; **RRBs** must also maintain **9% CRAR** (*2020 PYQ Q5*). |
| **Capital Conservation Buffer (CCB)** | 2.5% | **2.5%** (held in CET1) | Restricts dividends/bonuses if breached. |
| **Total CRAR incl. CCB** | **10.5%** | **11.5%** | CET1 incl. CCB = **8.0%** in India (`5.5% + 2.5%`). |
| **Countercyclical Capital Buffer (CCyB)** | 0%–2.5% | 0%–2.5% (**0% active**) | Built up during credit booms; currently unactivated in India. |
| **D-SIB Additional CET1 (Nov 23, 2026)** | Bucketed | **SBI (Bucket 4): +0.80%**<br>**HDFC (Bucket 2): +0.40%**<br>**ICICI (Bucket 1): +0.20%** | Applied **above CCB**; 2026 list retained identical 3 banks & buckets. |
| **Leverage Ratio** | 3.0% | **4.0%** (D-SIBs); **3.5%** (other SCBs) | `Tier 1 Capital / Total Exposure` (**ignores risk weights**!). |
| **Liquidity Coverage Ratio (LCR)** | $\ge 100\%$ | **$\ge 100\%$** | HQLA for **30-day** severe cash outflow stress; revised digital-deposit run-off norms eff. **1 Apr 2026**. |
| **Net Stable Funding Ratio (NSFR)** | $\ge 100\%$ | **$\ge 100\%$** | Available vs Required Stable Funding over **1 year**. |

*(2026 Updates: RBI issued **Minimum Capital Requirements for Market Risk Directions, 2026** on **21 Sep 2026** [Simplified Standardised Approach, effective **1 Apr 2027**]; Basel III revised Standardised Approach for Credit Risk takes effect 1 Apr 2027).*

**Prompt Corrective Action (PCA) Framework**: Triggered by RBI when a bank breaches capital (**CRAR / CET1**), asset quality (**NNPA $\ge 6\%$**), or **Leverage Ratio** thresholds across Risk Thresholds 1, 2, and 3—imposing dividend bans, branch expansion freezes, management compensation caps, or resolution.

### 3. Priority Sector Lending (PSL) — RBI Master Directions 2025 (Updated Sep 11, 2026)

PSL targets are computed as a percentage of **Adjusted Net Bank Credit (ANBC)** or **Credit Equivalent of Off-Balance Sheet Exposures (CEOBSE)**, whichever is higher (as of the preceding year):

| Category / Sub-Target | Domestic SCBs & FBs ($\ge 20$ branches) | Foreign Banks ($<20$ branches) | **Regional Rural Banks (RRBs)** | Small Finance Banks (SFBs) & UCBs |
|---|---|---|---|---|
| **Total Priority Sector** | **40%** | **40%** (up to 32% Export + $\ge 8\%$ other) | **75%** *(Medium Ent., Social Infra & RE capped at 15%)* | **60%** *(SFB target cut 75% $\to$ 60% from FY26)* |
| **Agriculture** | **18%** | N/A | **18%** | **18%** (SFBs); N/A (UCBs) |
| **Non-Corporate Farmers (NCFs)** | **14%** (within Agri) | N/A | **14%** | **14%** (SFBs) |
| **Small & Marginal Farmers (SMFs)** | **10%** (within Agri) | N/A | **10%** | **10%** (SFBs) |
| **Micro Enterprises** | **7.5%** | N/A | **7.5%** | **7.5%** |
| **Weaker Sections** | **12%** | N/A | **15%** | **12%** |

- **Regional Weighting (FY 2024–25 to FY 2026–27)**: Incremental organic PSL gets **125% weight** in credit-deficient districts (per capita PSL <₹9,000) and **90% weight** in credit-rich districts (>₹42,000).
- **Shortfall Penalty & PSLCs**: Shortfall banks must deposit funds into **RIDF** (NABARD), NHB, SIDBI, or MUDRA at low interest; banks trade **Priority Sector Lending Certificates (PSLCs)** (4 categories: *Agriculture, SF/MF, Micro Enterprises, General*) via RBI's **e-Kuber** without transferring underlying loan risk.

### 4. Financial Inclusion, Credit Guarantees & Social Security Schemes

| Scheme (Launch Date) | Target Group & Purpose | Exact Financial Limits, Rates & 2026 Status |
|---|---|---|
| **PMJDY** *(28 Aug 2014)* | Unbanked adults (JAM Trinity) | Zero-balance BSBD account, RuPay debit card (**₹2 lakh** accidental cover), **₹10,000 OD** (18–65 yrs); **59.09 crore** accounts & **₹3.17L cr** deposits (19 Aug 2026; 56% women). |
| **PMMY (MUDRA)** *(8 Apr 2015)* | Non-corporate, non-farm micro units (incl. agri-allied) | Collateral-free loans: **Shishu** ($\le$ ₹50k), **Kishore** (>₹50k–₹5L), **Tarun** (>₹5L–₹10L), **Tarun Plus** (>₹10L–**₹20L**, for repaid Tarun borrowers). **CGFMU** extended to **31 Mar 2031** (Nov 11, 2026) with **₹5,000 cr** corpus & fee cut **1% $\to$ 0.75%**. |
| **MSE Collateral-Free Limit** *(eff. 1 Apr 2026)* | Micro & Small Enterprises + PMEGP units | RBI circular **9 Feb 2026** doubled mandatory collateral-free loan limit from ₹10L to **₹20 lakh** (banks may waive up to ₹25L internally). |
| **PMJJBY** *(9 May 2015)* | Life insurance (any cause) | Entry **18–50 yrs** (renew to 55); **₹2 lakh** cover; premium **₹436/year** (revised from ₹330 in Jun 2022). |
| **PMSBY** *(9 May 2015)* | Accidental insurance only | Entry **18–70 yrs**; **₹2 lakh** death/total disability (**₹1L** partial); premium **₹20/year** (revised from ₹12). |
| **APY** *(9 May 2015)* | Guaranteed pension (unorganised sector) | Entry **18–40 yrs**; **₹1,000–₹5,000/month** pension from age 60; Cabinet extended to **FY 2030–31** (Jan 2026); >8.66 cr subscribers. |
| **Kisan Credit Card (KCC)** *(1998)* | Farmers, tenants, SHGs/JLGs, dairy/fisheries | **MISS** crop/allied cap **₹5 lakh** (7% rate minus 3% prompt-repay = **4% effective** up to ₹3L); collateral-free **₹2 lakh**; **RBI 19 Jun 2026 Directions** extend tenure **5 $\to$ 6 yrs** (eff. 1 Jan 2027), Flexi KCC ₹10k–₹50k. |
| **PM-SVANidhi** *(Jun 2020)* | Urban street vendors | Extended to **31 Mar 2030** (₹7,332 cr outlay): Tranches **₹15,000** (12m) $\to$ **₹25,000** (18m) $\to$ **₹50,000** (36m); 7% interest subsidy; **UPI-linked RuPay Credit Card** (₹10k–₹30k) after 2nd loan. |
| **PMEGP** *(2008, KVIC)* | New non-farm micro enterprises | Max project cost ₹50L (Mfg) / ₹20L (Service). Margin money (*Dec 2025 recall!*): **General** (10% own; 15% urban / 25% rural subsidy); **Special (SC/ST/OBC/Women/NER/Hill)** (**5%** own; **25% urban / 35% rural** subsidy). |
| **Stand-Up India** *(5 Apr 2016)* | SC, ST & Women greenfield units | Loans **₹10 lakh – ₹1 crore** per bank branch; original phase ended Mar 2025 (successor up to ₹2 cr announced). |

```mermaid
flowchart LR
  Std["Standard Asset (0 days)"] -->|"1-30d"| S0["SMA-0"]
  S0 -->|"31-60d"| S1["SMA-1"]
  S1 -->|"61-90d"| S2["SMA-2"]
  S2 -->|">90 days overdue"| Sub["Sub-standard (<=12 mo: 15%/25% prov.)"]
  Sub -->|">12 mo NPA"| Dbt["Doubtful (D1 25%, D2 40%, D3 100%)"]
  Dbt -->|"Uncollectible"| Loss["Loss Asset (100% Write-off)"]
  Sub --> Rec["Recovery: SARFAESI (60d notice), DRT (>=20L), IBC (>=1cr), NARCL"]
```

This flowchart traces loan asset deterioration from early delinquency (`SMA-0`, `SMA-1`, `SMA-2` within the 90-day window) to `NPA` buckets (`Sub-standard`, `Doubtful D1–D3`, `Loss`) and parallel resolution channels (`SARFAESI`, `DRT`, `IBC`, `NARCL`). Notice the core exam distinction: **SMA** accounts are **not** NPAs yet; only breaching **90 days** triggers NPA classification and stops accrual-based interest recognition.

## Mnemonics

- **SMA to Loss (`30-60-90-12`)**: **SMA-0** ($\le 30$), **SMA-1** (31–60), **SMA-2** (61–90), **Sub-standard** ($\le 12$ months after 90d), **Doubtful** ($>12$ months: **25%–40%–100%**).
- **RRB PSL (`75 – 18 – 15 – 10 – 7.5`)**: **75%** Total, **18%** Agri, **15%** Weaker Sections *(higher than SCBs' 12%!)*, **10%** SMF, **7.5%** Micro Enterprises.
- **Basel III India (`5.5 + 1.5 + 2 + 2.5 = 11.5`)**: **5.5%** CET1 + **1.5%** AT1 = **7%** Tier 1; + **2%** Tier 2 = **9%** CRAR; + **2.5%** CCB = **11.5%** Total.
- **Jan Suraksha Trio (`9 May 2015` — Kolkata)**: **PMJJBY** (Life, 18–50, **₹436**), **PMSBY** (Accident, 18–70, **₹20**), **APY** (Pension, 18–40, ₹1k–5k).

## Related notes

- [[Government Financial Inclusion and Rural Schemes 2026]]
- [[Indian Banking Structure and Regulators]]
- [[RBI Circulars and MPC Tracker 2026]]
- [[Union Budget 2026-27 and Financial Acts]]
- [[Banking and Financial Current Affairs Jun-Dec 2026]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **Dec 28, 2025 Scale-II/III Recall Topics (source: https://www.bankexamstoday.com/2026/01/ibps-rrb-gbo-scale-ii-iii-exam-analysis.html)**:
  Tested **Basel II – Minimum Capital Requirement (First Pillar)**, **Premium of PMSBY** (`₹20/year`), **PMEGP Margin Requirement for SC/ST** (`5%` beneficiary contribution; `25%` urban / `35%` rural subsidy), **MSME Medium Sector Investment Criteria** (enhanced via Mar 21, 2025 Gazette notification to investment $\le$ ₹125 cr, turnover $\le$ ₹500 cr), and **Education Loan Guarantee Scheme up to ₹7.5 Lakh** (PM-Vidyalaxmi 75% guarantee).
- **PYQ (`IBPS_RRB_GBO_Scale2_2020_BET.pdf` Q5 & Q29; `RRB_Clerk_Mains_2025_GA_Adda.pdf` Q14 & Q19)**:
  - `2020 Q5`: *RRB to keep CRAR?* $\to$ **9%**.
  - `2020 Q29`: *Which section of IBC amended to raise default limit from ₹1 lakh to ₹1 crore?* $\to$ **Section 4**.
  - `2025 Clerk Q14`: *Minimum members for an SHG in remote tribal areas?* $\to$ **5** (Five).
  - `2025 Clerk Q19`: *Year Agriculture Infrastructure Fund (AIF) launched?* $\to$ **2020**.
- **Expected (source: https://www.rbi.org.in/scripts/FS_Notification.aspx?Id=12799&Mode=0&fn=2754)**:
  *Q: Under the RBI Master Directions on Priority Sector Lending (updated September 11, 2026), what are the Overall PSL and Advances to Weaker Sections targets for Regional Rural Banks (RRBs) respectively?*
  (a) 40% and 12% (b) 60% and 12% (c) 75% and 12% (d) 75% and 15% (e) 60% and 15%.
  **Answer: (d) 75% and 15%**.
- **Expected (source: https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=62190)**:
  *Q: Effective April 1, 2026, the RBI doubled the mandatory collateral-free loan limit for Micro and Small Enterprises (MSEs) and PMEGP units from ₹10 lakh to:*
  (a) ₹15 lakh (b) ₹20 lakh (c) ₹25 lakh (d) ₹30 lakh (e) ₹50 lakh.
  **Answer: (b) ₹20 lakh**.

> [!summary] Quick revision
> - **NPA & SMA**: **SMA-0** (1–30d), **SMA-1** (31–60d), **SMA-2** (61–90d) $\to$ **NPA (>90 days)**: Sub-standard ($\le 12$ mo), Doubtful (D1/D2/D3: 25/40/100% secured), Loss (100%).
> - **Recovery**: **SARFAESI** (60-day notice, excludes agri land), **DRT** ($\ge$ ₹20L), **Lok Adalat** ($\le$ ₹20L), **IBC** ($\ge$ ₹1 cr; Sec 4), **Wilful Defaulter Draft** (Dec 2, 2026: ₹25L $\to$ **₹50L**).
> - **Basel III India**: **CET1 5.5%**, **Tier 1 7%**, **CRAR 9%** (RRBs **9%** too), **CCB 2.5%**, **Total 11.5%**; **D-SIBs (Nov 23, 2026)** = SBI (+0.80%), HDFC (+0.40%), ICICI (+0.20%); **LCR 100%** (30d), **NSFR 100%** (1 yr), Leverage **4% / 3.5%**.
> - **PSL Targets**: **SCBs 40%** (12% Weaker), **SFBs 60%** (from FY26), **RRBs 75%** (18% Agri, 10% SMF, 7.5% Micro, **15% Weaker**).
> - **Schemes**: **PMMY Tarun Plus** (>₹10L–₹20L; CGFMU to FY31); **MSE collateral-free ₹20L** (eff. Apr 1, 2026); **PMJJBY ₹436**, **PMSBY ₹20**, **APY** (to FY31); **KCC** (6-yr tenure eff. Jan 2027, ₹5L MISS, ₹2L collateral-free); **PM-SVANidhi** (₹15k/₹25k/₹50k, to Mar 2030).
