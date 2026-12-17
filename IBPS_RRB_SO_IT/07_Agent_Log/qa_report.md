# Independent QA Audit Report — IBPS RRB Officer Scale-II (IT Officer) [CRP-RRBs-XV]

> **Vault Navigation**: [[00_START_HERE|Start Here]] · [[ledger|Task Ledger]] · [[decisions|Decisions]] · [[fact_check_ledger|Fact-Check Ledger]] · [[_Unverified_Parking_Lot|Parking Lot]] · [[06_Mock_Tests/README|Mock Test Guide]]

- **Auditor**: Independent QA Reviewer (Role #15)
- **Audit Date**: `2026-12-17`
- **Vault Root**: `IBPS_RRB_SO_IT` (`00_START_HERE.md` through `07_Agent_Log/`)
- **Overall Verdict**: **PASS** *(with 1 trivial stale-URL hygiene fix applied and re-verified, plus 3 minor non-blocking observations documented below)*

---

## Executive Summary

| Gate / Audit Area | Scope & Method | Observed Result | Status |
|---|---|---|---|
| **1. CLI Gate Suite** | `examkit.py` (`lint`, `traceability`, `validate bank`, `link-check`, `selftest`) | `lint` 0 errors/0 warnings; `traceability` 32/32 covered; `validate bank` OK; `link-check` `ok=169, blocked=17, error=2, dead=0` (exit 0); `selftest` 32 passed, 0 failed, 1 skipped | **PASS** |
| **2. Mermaid SVG Render** | All `41` `mermaid` code blocks across `36` files (`03_Notes/` + `04_Current_Affairs_GK/`) rendered via `mmdc.cmd` + Chrome | `41 / 41` passed (`rc=0`, valid `<svg>` outputs `28.9 KB – 211.7 KB`); scratch SVGs cleaned | **PASS** |
| **3. Fact, PYQ & Expected Audit** | `14` claims (`21.5%`) from `fact_check_ledger.md`; `23` PYQs across all `9` archives + PDFs; `21` `expected` Qs across all `6` subjects + full `2,156`-Q schema check | `14/14` factual claims verified in notes (fixed `2` leftover `narendramodi.in` links); `23/23` PYQs verified verbatim in `.md` archives and PDFs; `21/21` `expected` Qs accurate with A–E options & explanations | **PASS** |
| **4. Mock Tests & Browser E2E** | All `15` `.manifest.json` files + real headless Chrome (`file://`) E2E on `Subject_IT_v1.html` & `Full_Scale2_IT_v1.html` | `15/15` manifests `warnings: []`, zero overlap (`720` unique Full Qs; `80` unique/subject); `0` console/page errors; `localStorage` reload persistence & exact negative scoring (`1/-0.25`, `0.5/-0.125`) verified | **PASS** |
| **5. Privacy, Tags & Study Plan** | Full vault scan (`.md`, `.json`, `.html`), wikilink resolution, `01_Study_Plan.md` completeness | `0` `[VERIFY]`/`TODO`/`TBD`/personal identifiers/local paths; `0` unresolved wikilinks or file links; all `36` notes/CA files and `15` mocks mapped across `Dec 17–19` | **PASS** |

---

## 1. CLI Gate Suite Results

All commands were executed with `$py = "$env:AG_TOOLS_HOME\pyenv\Scripts\python.exe"` (`D:\Softwares\pyenv\Scripts\python.exe`) and `$K = "C:\Users\supre\.agents\skills\exam-primer\scripts\examkit.py"` treated strictly as a CLI black box.

### Final Post-Fix Verification Run

| Command | Exit Code | Exact Observed Output |
|---|---|---|
| `& $py $K lint --root . --profile prep --all` | `0` | `lint: 62 markdown files, 36 notes checked -> 0 error(s), 0 warning(s)` |
| `& $py $K traceability --overwrite` | `0` | `32 lines: covered 32, partial 0, missing 0` → `wrote 02_Syllabus_and_Pattern/Traceability_Matrix.md` |
| `& $py $K validate bank 05_Resources\Question_Bank\question_bank.json` | `0` | `bank: OK` |
| `& $py $K link-check --root . --timeout 10` | `0` | `checking 188 unique URL(s) (read-only GET/HEAD) ... summary: blocked=17, error=2, ok=169` |
| `& $py $K selftest` | `0` | `selftest: 32 passed, 0 failed, 1 skipped` (`SKIP build-review: review_template.html not shipped in this skill`) |

### `traceability` Matrix Verification (`02_Syllabus_and_Pattern/Traceability_Matrix.md`)
- Confirmed **`32` syllabus lines**: `32` `covered`, `0` `partial`, `0` `missing`.
- Confirmed `PYQs` and `Expected` columns populated cleanly and sum exactly to the question bank totals:
  - `PYQs`: `289` (PK) + `350` (Reasoning) + `200` (FA) + `339` (English) + `372` (CK) + `252` (Quant & DI) = **`1,802`**
  - `Expected`: `100` (PK) + `40` (Reasoning) + `60` (FA) + `25` (English) + `99` (CK) + `30` (Quant & DI) = **`354`**
  - Note: `P1-1.7` (*Software Engineering*) and `P1-1.8` (*Web Technologies*) have `0` `expected` questions (supported by `4` and `6` verbatim PYQs respectively).

### `link-check` Investigation & Trivial Hygiene Fix Applied
- **Initial run** (`189` unique URLs, exit code `1`): `ok=169, blocked=16, dead=1, error=3`.
  1. Initial `DEAD` (`404`): https://csrc.nist.gov/pubs/fips/197/final (`07_Agent_Log/fact_check_ledger.md`). Tested directly with Python `urllib` + `Mozilla/5.0` User-Agent and observed `HTTP 200`; on the final `link-check` re-run it resolved cleanly as `ok` (`dead=0`).
  2. `ERROR` (`Read timed out`): The timed-out `narendramodi.in` CGFMU link appeared in `03_Notes/02_Financial_Awareness/NPA Basel PSL and Inclusion Schemes.md:11` (frontmatter `sources`) and `04_Current_Affairs_GK/Government Financial Inclusion and Rural Schemes 2026.md:30` (table link), even though `07_Agent_Log/fact_check_ledger.md:45` logged replacing that timed-out URL with https://www.pib.gov.in/PressReleasePage.aspx?PRID=2334976&lang=1&reg=3 .
     - **Trivial Fix Applied**: Replaced both leftover `narendramodi.in` references with the verified https://www.pib.gov.in/PressReleasePage.aspx?PRID=2334976&lang=1&reg=3 URL (matching `fact_check_ledger.md:45` and `Government Financial Inclusion and Rural Schemes 2026.md:7`).
- **Final run** (`188` unique URLs, exit code `0`): `ok=169, blocked=17, error=2, dead=0`.
  - Remaining `2` `error`s are both Indian government TLS intermediate/self-signed chain issues in `07_Agent_Log/fact_check_ledger.md`: `financialservices.gov.in/.../DFS-ANNUAL-REPORT-ENGLISH-2025-26.pdf` (verified `HTTP 200 application/pdf` with unverified TLS context) and `incometaxindia.gov.in/w/mat-and-amt` (returns `HTTP 403` bot-guard after TLS handshake).
  - Remaining `17` `blocked` URLs are HTTP `401`/`403` bot-protection responses (`15` `pib.gov.in` links, `1` `fatf-gafi.org` link, `1` `iso.org` link).

---

## 2. Mermaid SVG Render Verification

- Discovered **`41` ` ```mermaid ` blocks** across **`36` files** (`32` notes in `03_Notes/` + `4` digests in `04_Current_Affairs_GK/`).
- Extracted all `41` blocks to temporary scratch files and rendered each independently with `D:\SUPREETH N\Program Files\npm_global\mmdc.cmd` + Puppeteer config pointing to `C:\Program Files\Google\Chrome\Application\chrome.exe`.
- **Result**: **`41 / 41` PASS** (`rc=0`, every output began with `<svg` and ranged from `28,892` bytes for the `timeline` diagram in `Banking and Financial Current Affairs Jun-Dec 2026.md` to `211,666` bytes for `Data Structures and Algorithms.md`).
- Verified all `41` temporary `.mmd` and `.svg` files and `mermaid_check/` directory in scratch were deleted after verification.

---

## 3. Random ≥10% Audit of Facts, Verbatim PYQs & Expected Questions

### A. Fact-Check Ledger Spot-Check (`14 / 65` rows = `21.5%`, requirement `>= 7`)

| Ledger Row | Claim Verified | Cited Note(s) Checked | Audit Verdict |
|---|---|---|---|
| `#5` | 64th MPC (Dec 4, 2026): Repo `6.00%` (+50 bps, 5–1; Nagesh Kumar +25 bps), SDF `5.75%`, MSF/Bank `6.25%`, Reverse Repo `3.35%`, stance calibrated tightening (5–1; Ram Singh Neutral) | `RBI Circulars and MPC Tracker 2026.md:38-40`, `Monetary Policy and RBI Tools.md:35-43` | **PASS** |
| `#12` | Suspected Money Mule KYC SOP (Nov 27, 2026, eff. Jul 1, 2027): 7d customer reply, 7d bank decision, 30d LEA window, lift hold Day 31 | `RBI Circulars and MPC Tracker 2026.md:53`, `Digital Payments and NPCI Systems.md:79` | **PASS** |
| `#14` | Small-Value Fraudulent EBT Compensation (`RBI/2026-27/171`, Jun 24, 2026, eff. Jan 1, 2027): gross `<= ₹50,000`, `85%` or `₹25,000`, report within `5 days` | `RBI Circulars and MPC Tracker 2026.md:61`, `Digital Payments and NPCI Systems.md:78` | **PASS** |
| `#20` | MSE & PMEGP mandatory collateral-free limit doubled `₹10L -> ₹20L` eff. Apr 1, 2026 (`PR 62190`) | `NPA Basel PSL and Inclusion Schemes.md:97`, `Government Financial Inclusion and Rural Schemes 2026.md:35` | **PASS** |
| `#22` | RBI DG Rohit Jain appointed May 2, assumed charge May 4, 2026 alongside Janakiraman, Gupta, Murmu | `Regulatory Heads and Appointments Dec 2026.md:40, 50` | **PASS** |
| `#34` | Emirates NBD–RBL Bank 60% takeover (Jun 18, 2026); branch amalgamation effective date revised Dec 1, 2026 → Apr 1, 2027 (`Sec 44A(4)`) | `Banking and Financial Current Affairs Jun-Dec 2026.md:29`, `Indian Banking Structure and Regulators.md:41-42` | **PASS** |
| `#39` | RRBs 50:15:35 shareholding; `28` RRBs (Phase IV May 1, 2025) across `26` States & `3` UTs (Puducherry, J&K, Ladakh) | `Indian Banking Structure and Regulators.md:66-68` | **PASS** |
| `#45` | CGFMU extended till Mar 31, 2031, `₹5,000 cr` corpus, fee cut `1% -> 0.75%` | `Government Financial Inclusion and Rural Schemes 2026.md:30`, `NPA Basel PSL and Inclusion Schemes.md:96` | **PASS** *(after fixing leftover `narendramodi.in` link)* |
| `#48–#49` | Union Budget 2026–27 (BE): Total Exp `₹53,47,315 cr`, Capex `₹12,21,821 cr`, Eff Capex `₹17,14,523 cr`, FD `4.3%`, Debt `55.6%` → `50±1%` by FY31 | `Union Budget 2026-27 and Financial Acts.md:32-42` | **PASS** |
| `#55–#56` | AES (FIPS 197): 128-bit block, 128/192/256-bit keys (10/12/14 rounds); DES: 64-bit block, 56 effective + 8 parity bits | `Information Security and Cryptography.md:54, 56` | **PASS** |
| `#57–#58` | CERT-In 6-hour cyber incident reporting + 180-day log retention; ISO 22301 BCMS | `Banking Technology and Emerging IT.md:70-76` | **PASS** |
| `#60` | Selective Repeat ARQ max window size `2^(m-1)` | `Data Communication and Computer Networks.md:74` | **PASS** |
| `#62` | HTTP Idempotency (`GET`, `PUT`, `DELETE` idempotent; `POST` non-idempotent) | `Web Technologies and Server Stack.md:59-65` | **PASS** |
| `#64–#65` | Excel `1,048,576 × 16,384` (`XFD`), `32,767` chars/cell, zoom `10%–400%`; Word zoom `10%–500%`; PowerPoint zoom `10%–400%` | `MS Office Suite Word Excel PowerPoint.md:22, 24, 55` | **PASS** |

### B. Question Bank Quality Sweep (`2,156` Qs) & Verbatim PYQ Audit (`23` Sampled Across All `9` Archives + PDFs)

- **Whole-Bank Structural Checks (`2,156` Qs, `2,156` unique IDs, `0` duplicate stems, `0` invalid keys)**:
  - `bad_opts` (not `A–E`): **`1` PYQ** (`2023-FA-P033`, IBPS RRB Scale-II 2023 BET) has 4 options (`A–D`) because the underlying source PDF (`IBPS_RRB_Scale2_2023_BET.pdf`) printed only 4 choices (`a–d`). All `354` `expected` questions have full 5 options `A–E`.
  - `short_exp` (`< 10` chars): **`24` PYQs** carry single-token PDF-extracted suffixes (`'2'`, `'5'`, `'bec'`, `'5th'`, etc.) where the memory-based PDF placed `Answer (x): <token>` without a prose explanation. All `354` `expected` questions have non-empty explanations (`min length = 43` chars).
- **23 Verbatim PYQs Sampled (`100%` matched `.md` archive stem + all options + underlying `.pdf` in `05_Resources/PYQ_Archive/pdfs/`)**:
  - `2022_IBPS_SO_IT_Mains.md` (`IBPS_SO_IT_Mains_2022_Adda.pdf`): `2022-IT-P006`, `2022-IT-P037`, `2022-IT-P022`
  - `2023_IBPS_SO_IT_Mains.md` (`IBPS_SO_IT_Mains_2023_Adda.pdf`): `2023-IT-P026`, `2023-IT-P060`, `2023-IT-P004`
  - `2024_IBPS_SO_IT_Mains.md` (`IBPS_SO_IT_Mains_2024_Adda.pdf`): `2024-IT-P019`, `2024-IT-P025`, `2024-IT-P012`
  - `2025_IBPS_SO_IT_Mains.md` (`IBPS_SO_IT_Mains_2025_Adda.pdf`): `2025-IT-P096`, `2025-IT-P005`, `2025-IT-P042`
  - `2023_IBPS_RRB_Scale2_GBO.md` (`IBPS_RRB_Scale2_2023_BET.pdf`): `2023-CK-P021`, `2023-CK-P035`
  - `2021_2024_RRB_Computer_Capsule_PYQs.md` (`IBPS_RRB_Computer_Capsule_2025_Adda.pdf`): `2023-CK-P085`, `2023-CK-P117`
  - `2021_2023_IBPS_RRB_PO_Clerk_Mains.md`: `2023-RE-P103` (multi-paper stem), `2022-EN-P049` (`RRB_Clerk_Mains_2022_Adda.pdf`)
  - `2024_IBPS_RRB_PO_Clerk_Mains.md` (`RRB_PO_Mains_2024_Full_Adda.pdf`): `2024-RE-P009`, `2024-FA-P011`
  - `2025_IBPS_RRB_PO_Clerk_Mains.md`: `2025-RE-P034` (`IBPS_RRB_PO_Mains_2025_Full_Adda.pdf`, `RRB_PO_Mains_2025_Reasoning_Adda.pdf`), `2025-FA-P005` (`RRB_PO_Mains_2025_GA_Adda.pdf`), `2025-CK-P058` (`IBPS_RRB_PO_Mains_2025_Full_Adda.pdf`)

### C. Expected Questions Audit (`21` Sampled Across All `6` Subjects)

Every sampled `expected` question was manually verified for 5-option `A–E` completeness, non-empty explanation, Markdown/math integrity, and answer-key correctness:
- **Professional Knowledge (`4/100`)**: `2026-IT-E082` (C `switch` fall-through → `213`, key `A`), `2026-IT-E013` (IPv6 lacks Broadcast, key `B`), `2026-IT-E072` (Thrashing, key `C`), `2026-IT-E031` (SQL second-highest salary `60000`, key `A`) — **4/4 PASS**
- **Financial Awareness (`4/60`)**: `2026-FA-E023` (MSE collateral-free `Rs 20 lakh`, key `D`), `2026-FA-E037` (RTGS/NEFT/IMPS limits, key `B`), `2026-FA-E043` (GMS MLTGD discontinued Mar 26, 2025, key `B`), `2026-FA-E060` (NaBFID expansion, key `D`) — **4/4 PASS**
- **Computer Knowledge (`4/99`)**: `2025-CK-E130` (SMTP outgoing email, key `A`), `2025-CK-E137` (BCC hidden recipients, key `B`), `2025-CK-E080` (Charles Babbage, key `C`), `2025-CK-E112` (`Win + L` lock, key `C`) — **4/4 PASS**
- **Reasoning (`3/40`)**: `2026-RE-E016` (Coded Inequality `K > L >= M = N`, key `A`), `2026-RE-E035` (Strong/Weak Argument, key `A`), `2026-RE-E006` (6-auditor schedule puzzle, `Sep 24 = D`, key `C`) — **3/3 PASS**
- **Quantitative Aptitude & DI (`3/30`)**: `2026-QA-E002` (DI avg SMA/NPA `(12+20+16+18)/4 = 16.5 Cr`, key `C`), `2026-QA-E004` (75% of 140 = `105 Cr`, key `B`), `2026-QA-E015` (Train `15/3600 hr` < Boat `24 km/h`, key `B`) — **3/3 PASS**
- **English Language (`3/25`)**: `2026-EN-E008` (`along with` verb agreement error `B`, key `B`), `2026-EN-E007` (Cloze `temper`, key `B`), `2026-EN-E006` (Cloze `flag`, key `B`) — **3/3 PASS**

---

## 4. Offline CBT Mock Tests & Real Browser E2E Verification

### A. Manifest & Overlap Audit (`15 / 15` Mocks)

| Mock Track | Files Verified | Q Count / Breakdown | Section Split | Warnings | Unique / Overlap |
|---|---|---|---|---|---|
| **Full v1 & v2** | `Full_Scale2_IT_v1..v2.html.manifest.json` | `240` (`168` PYQ + `72` expected) | `40` Qs × `6` sections | `[]` | `720` total / `720` unique / **`0` overlap** across v1–v3 |
| **Full v3** | `Full_Scale2_IT_v3.html.manifest.json` | `240` (`185` PYQ + `55` expected) | `40` Qs × `6` sections | `[]` | *(included above)* |
| **Subject CK v1–v2** | `Subject_CK_v1..v2.html.manifest.json` | `40` each (`28` PYQ + `12` expected) | `40` CK | `[]` | `80` unique / **`0` overlap** |
| **Subject English v1–v2** | `Subject_English_v1..v2.html.manifest.json` | `40` each (`28` PYQ + `12` expected) | `40` English | `[]` | `80` unique / **`0` overlap** |
| **Subject FA v1–v2** | `Subject_FA_v1..v2.html.manifest.json` | `40` each (`28` PYQ + `12` expected) | `40` FA | `[]` | `80` unique / **`0` overlap** |
| **Subject IT v1–v2** | `Subject_IT_v1..v2.html.manifest.json` | `40` each (`28` PYQ + `12` expected) | `40` PK | `[]` | `80` unique / **`0` overlap** |
| **Subject Quant v1–v2** | `Subject_Quant_v1..v2.html.manifest.json` | `40` each (`28` PYQ + `12` expected) | `40` Quant & DI | `[]` | `80` unique / **`0` overlap** |
| **Subject Reasoning v1–v2** | `Subject_Reasoning_v1..v2.html.manifest.json` | `40` each (`28` PYQ + `12` expected) | `40` Reasoning | `[]` | `80` unique / **`0` overlap** |

Also verified all `15` `.html` files have valid top-level `var DATA=` payloads matching `150` min (Full) and `25` min (Subject) with `0` missing bank IDs.

### B. Real Browser E2E Test (Headless Chrome via Puppeteer over `file://`)

1. **`06_Mock_Tests/Subject_IT_v1.html`**:
   - Loaded cleanly via `file://` (`0` console errors, `0` page errors).
   - Instructions screen (`25 min`, `40 Qs`, `+1 / -1/4`) → clicked `#btnBegin`.
   - Answered Q1 (`2026-IT-E067`, key `B` → selected `B`) + **Save & next**, Q2 (`2025-IT-P038`, key `D` → intentionally selected `A`) + **Save & next**, Q3 → **Mark for review** (`✓Answered (2)`, `–Not answered (1)`, `□Not visited (37)`, `⚑Marked for review (1)`).
   - Waited ~2.2s (`25:00` → `24:58`, `localStorage` key `examkit:23a6177a8a44` populated), reloaded page (`page.reload()`), confirmed exact state restore (`Question 29 of 40`, timer `24:58`, `✓Answered (2)`, `⚑Marked for review (1)`).
   - Submitted via `#btnSubmit` → `#dsYes`: Scorecard displayed **`0.75 / 40`** (`Correct: 1`, `Wrong: 1`, `Unattempted: 38`, `Accuracy: 50%`), matching `1 - 0.25 = 0.75`.
   - Clicked **Review answers**: Displayed filter tabs (`All (40)`, `Correct (0)`, `Wrong (1)`, `Unattempted (39)`), `Your answer` vs `✓ Correct answer`, negative mark `-0.25`, explanation text, and source label (`Expected question source` / `Previous-year question 2025 source`).
2. **`06_Mock_Tests/Full_Scale2_IT_v1.html`**:
   - Loaded cleanly via `file://` (`0` console errors, `0` page errors).
   - Clicked `#btnBegin`, answered Q1 (`B`, `+1.0`) and Q2 (`A`, `-0.25`) in **Professional Knowledge**; switched to **English Language (40)** (`Question 121 of 240`), answered Q121 (`C`, `+0.5`) and Q122 (`A`, `-0.125`); switched to **Computer Knowledge (40)** (`Question 161 of 240`), answered Q161 (`D`, `+0.5`) and marked Q162 for review; switched to **Quantitative Aptitude & Data Interpretation (40)** (`Question 201 of 240`).
   - Waited ~2.2s (`2:30:00` → `2:29:58`), reloaded page (`page.reload()`), confirmed exact cross-section restore (`timer: 2:29:58`, `✓Answered (5)`, `–Not answered (4)`, `□Not visited (231)`, `⚑Marked for review (1)`).
   - Submitted test: Scorecard verified **`1.63 / 200`** (`1.625` rounded to 2 decimals: PK `0.75 / 40`, English `0.38 / 20` [`0.375` displayed rounded], Computer Knowledge `0.5 / 20`, Reasoning/FA/Quant `0 / 40`). Clicked **Review answers** → verified full 240-Q solution panel rendered cleanly with `0` console/page errors.

- **Non-blocking UI Rendering Observation**: In `Subject_IT_v1.html` Q24 (`2026-IT-E082`, C code block) and Q29 (`2026-IT-E095`, Markdown pipe table), the mock HTML engine preserves line breaks and spacing cleanly (`white-space: pre-wrap`), but renders raw fenced backticks (```` ```c ````) and Markdown pipe tables (`| TID | ... |`) as plain text rather than HTML `<code>`/`<table>` tags (`hasPreCode: false`, `hasTableTag: false`). Readability remains intact, though visual formatting is plain text.

---

## 5. Privacy, Forbidden Tags, Structure & Study Plan Audit

- **Forbidden Tags & Hedging Scan** (across all `.md`, `.json`, and `.html` vault files outside `.examkit_cache/`):
  - **`0`** occurrences of `[VERIFY]`, `TODO`, `TBD`.
  - All matches of `placeholder`, `probably`, `I think`, `user@gmail.com`, and 10-digit strings (`6493781539`, `6472365972`, `7853468359`) were verified to be legitimate verbatim content inside MS PowerPoint (`"1 placeholder"`), Reasoning digit-manipulation, Computer email-anatomy, and English RC/Error-Spotting PYQs.
- **Personal Identifiers Scan**:
  - **`0`** occurrences of applicant names (`Supreeth`), local paths (`C:\Users\supre`), roll/registration numbers, personal emails, personal phone numbers, or personal DOBs (only generic Clause K tie-breaker phrase `Date of Birth` in `02_Syllabus_and_Pattern/Exam_Brief.md:52`).
- **Vault Structure, Frontmatter & Wikilinks**:
  - All `36` notes/CA files have `last_verified: 2026-12-17` and `> [!summary] Quick revision` callouts.
  - `00_START_HERE.md`: `12` wikilinks (`0` unresolved), `2` markdown file links (`0` unresolved).
  - `01_Study_Plan.md`: `39` wikilinks (`0` unresolved), `15` markdown file links (`0` unresolved); covers **100% (`36/36`)** of `03_Notes/` + `04_Current_Affairs_GK/` files and **100% (`15/15`)** of `06_Mock_Tests/*.html` mocks across a realistic 3-day sprint (`Dec 17`, `Dec 18`, `Dec 19`) ahead of the **`2026-12-20`** exam.
- **Minor Non-Blocking Observations Summary**:
  1. `24` verbatim PYQs carry `<10`-char PDF-extracted answer-suffix strings in `explanation`, and `1` verbatim PYQ (`2023-FA-P033`) has `4` options (`A–D`) matching the source PDF.
  2. Mock HTML renders fenced code blocks and Markdown tables inside question stems as pre-wrapped plain text rather than `<code>`/`<table>` HTML elements.
  3. `2` `fact_check_ledger.md` Indian government URLs fail Python SSL verification (`financialservices.gov.in` missing intermediate CA; `incometaxindia.gov.in` self-signed/403 bot guard) and `17` government/ISO/FATF URLs return `401`/`403` to automated `link-check` requests.
