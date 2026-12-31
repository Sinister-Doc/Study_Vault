# Source Registry — KEA FDA 2026–27

> Last verified: **2026-12-30**. Official sources always take precedence over Tier 2 archives and Tier 3 blogs/notes.
> **Link-check note:** `dsert.karnataka.gov.in`, `planning.karnataka.gov.in`, `pue.karnataka.gov.in`, and `textbooks.karnataka.gov.in/` are verified live via web search/Jina reader; Python `examkit.py link-check` hits local TLS issuer errors on the first three `.gov.in` intermediate certificates and a 500 on KTBS bare HEAD/GET requests (`/textbooks/en` returned 404, so root `/` is listed).

| Rank | Name | URL | Good for | Tier | Last checked |
|---:|---|---|---|---|---|
| 1 | KEA Official Portal | https://cetonline.karnataka.gov.in/kea | Master recruitment portal, notifications, corrigenda, schedules, answer keys, results | official | 2026-12-30 |
| 2 | KEA Group-C FDA & SDA (RPC) — 2026 | https://cetonline.karnataka.gov.in/kea/gpcfdasdarpc2026.aspx | Official RPC FDA/SDA notifications (ED/KEA/14 & 16/Recruitment/2026), addenda, corrigenda, exam schedule | official | 2026-12-30 |
| 3 | KEA Group-C FDA & SDA (KK) — 2026 | https://cetonline.karnataka.gov.in/KEA/gpcfdasdakk2026 | Official Kalyana Karnataka FDA/SDA notifications, corrigenda, updates | official | 2026-12-30 |
| 4 | KEA Question Papers Portal 2026 (QP2026) | https://www.cetonline.karnataka.gov.in/kea/QP2026 | Official 2026 question booklets and answer keys across KEA exams | official | 2026-12-30 |
| 5 | KEA Question Papers Archive (Qpaper) | https://cetonline.karnataka.gov.in/kea/Qpaper | Official KEA historical question paper and key archive | official | 2026-12-30 |
| 6 | Government of Karnataka Portal | https://karnataka.gov.in | Official state policies, welfare schemes, cabinet decisions, administrative releases | official | 2026-12-30 |
| 7 | Karnataka Economic Survey Reports (Planning Dept) | https://planning.karnataka.gov.in/101/economic-survey-reports/en | Official annual Economic Survey of Karnataka index (2025–26 & earlier) | official | 2026-12-30 |
| 8 | Karnataka Economic Survey 2025–26 (PDF) | https://planning.karnataka.gov.in/uploads/media_to_upload1772862925.pdf | Authoritative GSDP, fiscal, agriculture, IT, social-sector & regional-imbalance statistics | official | 2026-12-30 |
| 9 | Karnataka Textbook Society (KTBS) | https://textbooks.karnataka.gov.in/ | Official Class 1–10 Kannada & English textbooks (History, Geography, Polity, Science, Grammar) | official | 2026-12-30 |
| 10 | DSERT Karnataka | https://dsert.karnataka.gov.in/english | Official state curriculum, teacher handbooks, and revised workbooks | official | 2026-12-30 |
| 11 | Dept of School Education (Pre-University / PUC) | https://pue.karnataka.gov.in/new-page/TEXT%20BOOKS/en | Official I & II PUC NCERT-adopted textbooks (Polity, History, Economics, Computer Science) | official | 2026-12-30 |
| 12 | Press Information Bureau (PIB India) | https://pib.gov.in | Official Union Government schemes, bills, awards, S&T, defence, and national current affairs | official | 2026-12-30 |
| 13 | India Code (Central Acts Repository) | https://www.indiacode.nic.in | Exact text of Constitution-linked statutes, RTI, Disaster Management, Tribunals, & Amendments | official | 2026-12-30 |
| 14 | KEA VAO Recruitment 2026 (RPC) | https://cetonline.karnataka.gov.in/kea/vaorpc2026 | Comparable 2026 KEA Group-C benchmark (keys, final marks, pattern alignment) | official | 2026-12-30 |
| 15 | KEA VAO Recruitment 2026 (KK) | https://cetonline.karnataka.gov.in/kea/vaokk2026 | Comparable 2026 KK KEA Group-C benchmark | official | 2026-12-30 |
| 16 | Learn with Anil — KEA FDA/SDA PYQs (2023–2026) | https://learnwithanil.in/karnataka-fda-sda/pyqs.html | Verbatim bilingual archive of 16 KEA FDA/SDA/VAO/KLC papers (1,586 Qs) with KEA final revised keys | trusted | 2026-12-30 |
| 17 | Learn with Anil — Syllabus & PYQ Weightage | https://learnwithanil.in/karnataka-fda-sda/syllabus-exam-pattern.html | Independent cross-check of exam pattern, 35:35:30 Paper-2 split, and subject-wise counts | trusted | 2026-12-30 |
| 18 | Guru Bhramma — 135 Free Karnataka PYQ PDFs | https://gurubhramma.me/papers | Free downloadable KEA FDA/SDA/VAO/Group-C original bilingual question booklet PDFs (2002–Dec 2026) | trusted | 2026-12-30 |
| 19 | Sadhisu — Karnataka Exam Prep & Free PDFs | https://sadhisu.com/ | Free FDA Blueprint PDF, bilingual static GK practice sets, glossaries, Karnataka CA summaries | trusted | 2026-12-30 |
| 20 | TestPYQ — KEA FDA/SDA Syllabus Tracker | https://testpyq.com/kea-fda-sda-syllabus | Independent syllabus checklist and standard reference-book mapping | other | 2026-12-30 |

## Notes on Use
- **Primary PYQ Sourcing:** All verbatim questions in `FDA/05_Resources/Question_Bank/pyq_raw_fda.json` are sourced from Rank 16 (`source_tier: 2`), cross-referenced to KEA revised final key dates; original booklet PDFs can be cross-checked visually against Ranks 4, 5, and 18.
- **Current Affairs & Economy:** Prefer Ranks 6, 7, 8, and 12 for exact dates, scheme names, and Karnataka fiscal numbers.
- **Degree-Level FDA Depth:** Supplement KTBS (Rank 9) with PUC/NCERT textbooks (Rank 11), India Code statutory text (Rank 13), and Economic Survey 2025–26 (Rank 8) to handle FDA's multi-statement and UPSC-style Paper-1 questions.


## Canonical Textbook & Statutory References (Synced from `StudyArchive/KPSC/AGY` & `VAO/AGY`)
| Subject | Canonical Textbook / Statute | Used In |
|---|---|---|
| Karnataka History & Culture | **Dr. Suryanath U. Kamath**, *A Concise History of Karnataka*; *Epigraphia Carnatica* (B. L. Rice); KTBS Class 6–10 & PUC History | `05_Deep_Karnataka_History/` |
| Indian History & National Movement | **R. S. Sharma**, *India's Ancient Past*; **Satish Chandra**, *Medieval India*; **Rajiv Ahir (Spectrum)**; **Bipan Chandra**; NCERT Class 6–12 | `06_Deep_Indian_History/` |
| Geography (KA, India & World) | **Prof. K. Ranganatha / Dr. M. B. Patil**, *Geography of Karnataka*; **G. C. Leong**; **Majid Husain**, *Geography of India*; NCERT Class 11–12 | `07_Deep_Geography_Karnataka_and_World/` |
| Polity, Governance & PRIs | **M. Laxmikanth**, *Indian Polity*; **D. D. Basu**; **2nd ARC Reports** (1st/4th/6th, `darpg.gov.in`); KA Gram Swaraj & Panchayat Raj Act 1993; Sakala Act 2011 (2026 Amend); Land Reforms Act 1961/1974/2020 | `08_Deep_Polity_and_Governance/` |
| Economic Survey & Economy | Official **674-p Economic Survey of Karnataka 2025–26 PDF** (`des.karnataka.gov.in`); Karnataka Budget 2026–27 (`finance.karnataka.gov.in` / PRS); Union Budget 2026–27 (`indiabudget.gov.in`); **Ramesh Singh**, *Indian Economy* | `09_Deep_Economic_Survey_and_Budget/` |
