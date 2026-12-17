---
title: Digital Payments and NPCI Systems
syllabus_refs: [P1-3.4]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources:
  - https://www.npci.org.in/uploads/UPI_Consolidated_Circular_f9c023a0ef.pdf
  - https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2302664&lang=1&reg=3
  - https://www.rbi.org.in/Scripts/FAQView.aspx?Id=169
  - https://rbi.org.in/SCRIPTS/BS_PressReleaseDisplay.aspx?prid=63011
  - https://www.rbi.org.in/SCRIPTs/BS_PressReleaseDisplay.aspx?prid=64062
  - https://www.rbi.org.in/commonman/images/FAME202426022024.pdf
priority: high
---

# Digital Payments and NPCI Systems

> [!exam-focus]
> **Weightage & Trend**: Estimate derived from 2019–2025 IBPS RRB Scale-II GBO and 2025 RRB PO/Clerk Mains PYQ analyses: Expect **6–9 questions**—and even higher overlap for **Scale-II IT Officers** because Payment Architecture connects `P1-3.4` with `P1-1.10`.
> **Question Styles**: Exact transaction/wallet caps (`UPI P2P`, `UPI Lite`, `UPI 123PAY`, `RTGS`, `IMPS`), PSS Act 2007 regulator (`RBI`), UPI international expansion (`Japan` NOT live in 2025 PYQ; Cambodia/Greece/Uzbekistan added 2026), RBI portals/apps (`MANI`, `UDGAM`, `PRAVAAH`, `CIMS`, `MuleHunter.AI`), and Digital Rupee (`e₹`).
> **Typical Traps**: Thinking **NPCI** regulates payment systems (**RBI** regulates under the **PSS Act, 2007**; NPCI is the umbrella operator); citing an upper limit for **RTGS** (there is **no maximum limit**, only ₹2 lakh minimum); thinking **MANI** checks if a currency note is genuine or counterfeit (**MANI only identifies denomination** for the visually impaired); missing that RBI's June 24, 2026 small-value digital fraud compensation (**85% or ₹25,000**) covers **RRBs too** alongside CBs/SFBs/PBs/UCBs.

## Core explanation

### 1. Legal Backbone & NPCI Architecture

All payment and settlement systems in India are regulated, supervised, and authorized exclusively by the **Reserve Bank of India (RBI)** under the **Payment and Settlement Systems (PSS) Act, 2007** (*asked verbatim in RRB PO Mains 2025 Q2!*). Under **Section 10A** of this Act, zero Merchant Discount Rate (MDR) mandates were originally enforced for notified digital channels.

The **National Payments Corporation of India (NPCI)** was incorporated in **2008** (operational 2009, HQ **Mumbai**) as a **Section 8 (not-for-profit)** company promoted by RBI and IBA (10 core promoter banks originally, later broadened). Its two key subsidiaries are **NPCI International Payments Ltd (NIPL, 2020)** for global UPI/RuPay links, **NPCI Bharat BillPay Ltd (NBBL, 2021)** for bill payments, and the newly launched **NPCI Tech Solutions Ltd (4 Nov 2026)** headed by **Vishal Kanvaty** for AI, blockchain, and Digital Public Infrastructure (DPI).

### 2. UPI Ecosystem: Variants, Limits & 2026 Milestones

Launched for pilot on 11 April 2016 and commercially on **25 August 2016** (completing 10 years in August 2026), **Unified Payments Interface (UPI)** hit an all-time monthly record in **October 2026** of **25.47 billion transactions worth ₹31.53 lakh crore** (with daily throughput averaging 824 million txns/day in Nov 2026).

| UPI Product / Category | Per-Transaction / Daily Limit | Key Functional & 2026 Rules |
|---|---|---|
| **Standard UPI (P2P / General Merchant)** | **₹1,00,000** per txn / 24 hrs (max 20 P2P txns/day) | Instant bank-to-bank push/pull via VPA (`user@bank`); new-user 24-hr cap ₹5,000. |
| **UPI Enhanced Limit Categories** | **₹5,00,000** per txn | Tax payments, Hospitals & Educational Institutions, Capital Markets, **IPO/ASBA**, Insurance, Loan Collections (RBI/NPCI ₹5L cap). |
| **UPI Lite** | **₹1,000** per txn; **₹5,000** max wallet balance | On-device wallet for small PIN-less payments; reduces CBS load; **UPI Lite X** enables **offline** NFC transfer. |
| **UPI 123PAY** | **₹10,000** per txn | UPI for **feature phones** (4 modes: IVR call, app-based, missed call, proximity sound-based); uses NPCI's Server-Side Common Library (**SSCL**). |
| **UPI Circle** | Configurable by Primary User (standard P2P/sub-limits) | Consolidated Circular (18 Sep 2026): Primary user delegates payments to a Secondary User or **IoT device** via **Full Delegation** (pre-set limit; IoT allowed only here) or **Partial Delegation** (primary approves each txn). |
| **Hello! UPI** | Standard UPI limits | Voice-assisted conversational UPI payments (explicit user consent + AFA). |
| **UPI Tap & Pay** | No PIN up to **₹5,000** (NFC) | Launched **10 Sep 2026** by RBI Governor at the 7th Global Fintech Fest; tap unlocked NFC phone on POS terminal without opening an app. |
| **UPI AutoPay** | Up to ₹15,000 without AFA (higher limits up to ₹1L for MF/Insurance/CC) | Recurring e-mandates (*first adopted by ICICI Prudential Life — 2021 PYQ Q26*). |

**UPI MDR Framework Clarification (15 September 2026) & Vyapaar Saksham**:
- On **15 Sep 2026**, the Finance Ministry clarified that **UPI remains free (Nil MDR)** for **all P2P transfers**, **all merchant payments up to ₹2,000**, and **small merchants receiving up to ₹1 lakh/month via QR**. For general merchant payments **above ₹2,000**, NPCI proposed a **0.4% MDR** (capped at ₹300; flat ₹5 in essential sectors like railways/telecom/fuel/insurance/agri-inputs; 0.02% for MFs/securities), which NPCI **deferred on 13 October 2026** until after Diwali (no start date notified as of Dec 17, 2026).
- **UPI Vyapaar Saksham Scheme (NPCI Circular, 11 Nov 2026)**: Incentivizes acquiring banks with **₹300 per QR code** and **₹750 per soundbox** deployed for new small merchants (turnover $\le$ ₹40 lakh), funded by 5% of MDR collections.
- **UPI Global Expansion (NIPL)**: Operational across Bhutan, Nepal, Singapore, UAE, France, Sri Lanka, Mauritius, Namibia, and expanded in **2026** to **Cambodia** (KHQR, Jun 2), **Greece** (Jun 30), **Maldives** (Favara corridor Jul 30), **Qatar** (PosTransfer Aug), and **Uzbekistan** (UZQR, Aug 30). *(Remember **RRB PO Mains 2025 Q5**: **Japan** was NOT among operational UPI countries!)*

### 3. Core Interbank & Retail Payment Channels

| System | Operator | Availability | Minimum / Maximum Limit | Settlement & Core Mechanism |
|---|---|---|---|---|
| **RTGS** *(Real Time Gross Settlement)* | **RBI** | **24×7×365** (since Dec 2020) | **Min ₹2 lakh**; **No upper ceiling** (*Dec 2025 recall*) | Real-time, transaction-by-transaction gross settlement in central bank money; **LEI** (20-char Legal Entity Identifier) mandatory for non-individual txns **$\ge$ ₹50 crore**. |
| **NEFT** *(National Electronic Funds Transfer)* | **RBI** | **24×7×365** (since Dec 2019; 48 half-hourly batches) | **No min / No max** online; Walk-in cash **₹50,000** (*11 Nov 2026 DMT Directions*) | Deferred Net Settlement (DNS) in half-hourly batches; zero RBI fee on online retail savings txns; uses **SFMS** messaging. |
| **IMPS** *(Immediate Payment Service)* | **NPCI** | **24×7×365** | **₹1 min / ₹5 lakh max** per txn | Instant retail interbank transfer via IFSC+Account or MMID+Mobile (7-digit MMID). |
| **NACH** *(National Automated Clearing House)* | **NPCI** | Automated batch | No fixed RBI statutory cap | Bulk recurring credits/debits (salaries, SIPs, EMIs) and **APBS** (Aadhaar Payment Bridge System) for **Direct Benefit Transfer (DBT)** (*Dec 2025 recall*). |
| **AePS** *(Aadhaar Enabled Payment System)* | **NPCI** | 24×7 via Micro-ATMs / BCs | Bank-wise daily cap (typically ₹10,000/txn) | Aadhaar biometric authentication for cash withdrawal, deposit, balance enquiry, mini-statement at Business Correspondents. |
| **RuPay & BBPS & NETC FASTag** | **NPCI** | 24×7 | Per product/category | **RuPay** (domestic card rail); **BBPS** (Bharat BillPay interoperable utility/loan bills); **NETC FASTag** (RFID highway tolling). |

### 4. Digital Rupee (CBDC — e₹) & RBI's Digital Initiatives

- **Digital Rupee (e₹ — RBI FAQs Updated Oct 1, 2026)**:
  - **Legal Tender**: Direct digital liability of RBI (unlike UPI, which transfers commercial bank deposits); **zero interest**; two variants: **e₹-Wholesale (e₹-W)** (interbank G-Sec settlement, launched **1 Nov 2022**) and **e₹-Retail (e₹-R)** (public P2P/P2M, launched **1 Dec 2022**).
  - **UPI Interoperability & Programmability**: e₹ wallets (offered by pilot banks and non-banks) can scan **any standard UPI QR** (`@dr<bankname>` handle); cannot be topped up from credit accounts. Typical retail limits (e.g., SBI pilot): **₹10,000/txn**, **₹1,00,000 wallet capacity**. In 2026, **PMGKAY** foodgrain subsidy programmable e₹ launched in Chandigarh & Dadra/Nagar Haveli (**14 Aug 2026**), and Bank of India enabled user-level programmable e₹ (**29 Sep 2026**).
- **RBI's Digital Regulatory & Fraud-Prevention Portals**:
  - **UDGAM** (*Unclaimed Deposits – Gateway to Access inforMation*): Central portal to search **10+ year** unclaimed bank deposits transferred to **DEA Fund**.
  - **PRAVAAH** (*Platform for Regulatory Application, VAlidation and AutHorisation*): Single online portal for all RBI licensing/regulatory applications (used for SFB-to-Universal & UCB on-tap applications).
  - **CIMS** (*Centralised Information Management System*): Next-gen RBI regulatory data warehouse for bank returns.
  - **FinTech & EmTech Repositories**: RBI portals capturing Indian fintech entities and emerging tech adoption.
  - **MANI** (*Mobile Aided Note Identifier*) (*Dec 2025 recall!*): Free offline RBI app helping visually impaired users identify banknote denominations via audio (13 languages) & vibration; **does NOT authenticate genuine vs counterfeit notes**.
  - **MuleHunter.AI & IDPIC**: AI/ML mule-account detector built by **RBIH** (live across 26+ banks); **Indian Digital Payment Intelligence Corporation (IDPIC)** incorporated as Section 8 company (**16 Oct 2025**) to power real-time beneficiary risk scoring (Digital Payment Intelligence Platform — DPIP).
  - **RBI Digital Payments Index (DPI)**: Reached **536.85** for March 2026 (base March 2018 = 100, released Dec 1, 2026).

### 5. 2026 Fraud-Protection & Liability Rules

1. **Small-Value Fraudulent EBT Compensation (24 Jun 2026, effective 1 Jan 2027)**: Covers **Commercial Banks, RRBs, SFBs, Payments Banks, LABs, UCBs, and Rural Co-operative Banks**. Even if tricked into sharing credentials, a bona fide individual/sole proprietor losing up to **₹50,000** gets **85% of net loss or ₹25,000 (whichever is lower)** once in a lifetime—provided they report within **5 calendar days** to the bank and **1930 / NCRP** (cost split: 65% RBI, 10% customer bank, 10% beneficiary bank for domestic losses <₹29,412; ₹19,118 / ₹2,941 / ₹2,941 at ₹25,000).
2. **Money Mule KYC SOP (27 Nov 2026, effective 1 Jul 2027)**: Uniform time-bound SOP for banks (incl. RRBs) to place temporary **debit holds** on suspected mule accounts: notify customer immediately (digital) or EOD next working day $\to$ **7 calendar days** for customer explanation $\to$ **7 calendar days** for bank decision $\to$ refer to Police/NCRP-CFCFRMS $\to$ if no police direction within **30 calendar days**, release hold on **31st day** if EDD is satisfactory.

```mermaid
flowchart TD
  User["Payer Initiates Payment"] --> Choice{"Channel & Amount?"}
  Choice -->|">= Rs 2 Lakh (Gross)"| RTGS["RTGS (RBI, 24x7, No Upper Limit)"]
  Choice -->|"Any Amt (Batch / Walk-in <=50k)"| NEFT["NEFT (RBI, 48 Half-Hourly Batches, 24x7)"]
  Choice -->|"Instant <= Rs 5 Lakh"| IMPS["IMPS (NPCI, IFSC/MMID)"]
  Choice -->|"<= Rs 1L (Rs 5L Tax/IPO/Hosp)"| UPI["UPI / Tap & Pay / Circle (NPCI)"]
  Choice -->|"<= Rs 1k/txn (Offline/Wallet)"| Lite["UPI Lite (Rs 5k Wallet) / UPI 123PAY (Rs 10k)"]
  Choice -->|"Central Bank Cash Token"| CBDC["Digital Rupee e-Rupee (RBI Liability, Scans UPI QR)"]
```

This routing diagram contrasts RBI-operated core systems (`RTGS`, `NEFT`, `e₹`) with NPCI-operated retail rails (`IMPS`, `UPI`, `UPI Lite`, `123PAY`). The exam takeaway is separating **regulatory authority** (**RBI** under the PSS Act, 2007) from **operational clearing/switching** (**NPCI** for retail systems), and remembering exact threshold boundaries (**₹2 lakh min** for RTGS with **no max**, **₹5 lakh max** for IMPS & special UPI categories, **₹1,000/₹5,000** for UPI Lite, and **₹10,000** for UPI 123PAY).

## Mnemonics

- **UPI Caps Ladder (`1k – 5k – 10k – 1L – 5L`)**: UPI Lite **₹1k**/txn (**₹5k** wallet) $\to$ UPI 123PAY **₹10k** $\to$ Standard UPI **₹1L** $\to$ Tax/IPO/Hospital/Capital Market/Insurance **₹5L** (same ₹5L ceiling as **IMPS**).
- **RTGS vs NEFT vs IMPS**: **R**TGS = **R**ich/Real-time (**Min ₹2L, No Max**); **N**EFT = **N**o min/no max online (**48 batches/day**); **I**MPS = **I**nstant up to **₹5L**.
- **RBI Portals (`P-U-C-M`)**: **P**RAVAAH (Approvals), **U**DGAM (Unclaimed DEAF), **C**IMS (Data Warehouse), **M**ANI (Note Identifier — no fake check!) & **M**uleHunter.AI.

## Related notes

- [[Banking Technology and Emerging IT]]
- [[Banking and Financial Current Affairs Jun-Dec 2026]]
- [[RBI Circulars and MPC Tracker 2026]]
- [[Financial Markets and Banking Instruments]]
- [[Indian Banking Structure and Regulators]]
- [[Number Systems Logic and Abbreviations]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (`RRB_PO_Mains_2025_GA_Adda.pdf` Q2 & Q5)**:
  - Q2: *"Under the Payment and Settlement Systems (PSS) Act, 2007, which authority is primarily responsible for the regulation, supervision, and oversight of payment systems in India?"* $\to$ **Answer: (c) Reserve Bank of India**.
  - Q5: *"With reference to the international expansion of India’s Unified Payments Interface (UPI), which of the following countries is NOT among those where UPI services were operational as of late 2025?"* Options: (a) Bhutan (b) Singapore (c) France (d) Nepal (e) Japan $\to$ **Answer: (e) Japan**.
- **Dec 28, 2025 Scale-II/III Recall Topics (source: https://www.bankexamstoday.com/2026/01/ibps-rrb-gbo-scale-ii-iii-exam-analysis.html)**:
  Tested **MANI – Full Form** (*Mobile Aided Note Identifier*), **RTGS – Maximum Limit** (*No upper ceiling*), **Aadhaar-based Payment System via DBT**, **Organisation that Launched BHIM UPI** (*NPCI*), **Country where UPI is not Operational**, and **Google Pay UPI-powered Credit Card partner**.
- **Expected (source: https://www.npci.org.in/uploads/UPI_Consolidated_Circular_f9c023a0ef.pdf)**:
  *Q: Under NPCI's UPI Consolidated Circular (September 18, 2026), delegation to an IoT device under UPI Circle is permitted under which mode?*
  (a) Partial Delegation only (b) Full Delegation only (c) Both Full and Partial Delegation (d) UPI Lite X only (e) UPI 123PAY only.
  **Answer: (b) Full Delegation only**.
- **Expected (source: https://www.rbi.org.in/SCRIPTs/BS_PressReleaseDisplay.aspx?prid=64062)**:
  *Q: Under RBI's November 27, 2026 KYC Amendment Directions on Suspected Money Mule Accounts (effective July 1, 2027), how many calendar days does an account holder get to respond to a temporary debit hold, and after how many days without a police/LEA continuation direction must the bank lift the hold (subject to satisfactory EDD)?*
  (a) 5 days; 15 days (b) 7 days; 30 days (c) 10 days; 45 days (d) 7 days; 60 days (e) 15 days; 90 days.
  **Answer: (b) 7 days; 30 days** (hold lifted on the 31st day).

> [!summary] Quick revision
> - **PSS Act, 2007**: **RBI** regulates payment systems; **NPCI** (2008, Mumbai) operates UPI, IMPS, RuPay, NACH, AePS, BBPS, NETC.
> - **UPI Limits**: Standard P2P **₹1 lakh**; Tax/IPO/Hospitals/Education/Capital Markets/Insurance **₹5 lakh**; UPI Lite **₹1,000/txn & ₹5,000 wallet**; UPI 123PAY **₹10,000**; UPI Tap & Pay PIN-less **₹5,000**.
> - **RTGS / NEFT / IMPS**: RTGS **min ₹2L, no max** (24×7); NEFT **48 half-hourly batches** (24×7; walk-in ₹50k); IMPS **max ₹5L**.
> - **e₹ (CBDC)**: RBI direct liability, zero interest, scans **UPI QR** (`@dr<bankname>`); **DPI** reached **536.85** (Mar 2026).
> - **RBI Digital Tools**: **UDGAM** (unclaimed deposits), **PRAVAAH** (regulatory approvals), **MANI** (offline denomination identifier, NOT counterfeit detector), **MuleHunter.AI** (RBIH).
> - **2026 Fraud & Mule Rules**: **85% or ₹25,000** compensation (losses ≤₹50k, report in **5 days** to bank & 1930, eff. Jan 1, 2027, covers **RRBs** too); **Money Mule SOP** = **7-day** customer reply / **30-day** LEA review (eff. Jul 1, 2027).
