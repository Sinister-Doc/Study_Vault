# Decisions log

One entry per decision: date, options considered, choice, reason.


## 2026-12-30 — Phase 0/1/2 Framework Lock (KEA FDA 2026–27)

- **Reference date:** `2026-12-30` (used for retrieval dates, schedule check, and verification).
- **Official source inspection method:** All 8 FDA-relevant KEA PDFs in `Raw_Syllabus/` have 0 extractable characters (scanned Kannada images). Inspected visually at high resolution via `read_file` rather than relying on OCR or secondary sites. Also verified 3 additional live KEA PDFs (`fdasadrpc30112026kannada.pdf`, `FDA_RPC_15122026kannada.pdf`, `SDA_RPC_15122026kannada.pdf`) saved under `FDA/07_Agent_Log/_pdf_checks/`.
- **Key official URLs (retrieved 2026-12-30):**
  - Portals: `https://cetonline.karnataka.gov.in/kea/gpcfdasdarpc2026`, `https://cetonline.karnataka.gov.in/kea/gpcfdasdakk2026`
  - RPC Notification (`ED/KEA/14`, 29.10.2026): `https://cetonline.karnataka.gov.in/keawebentry456/gpcfdasdarpc2026/RPC_FDAkannada.pdf`
  - KK Notification (`ED/KEA/15`, 29.10.2026): `https://cetonline.karnataka.gov.in/keawebentry456/gpcfdasdakk2026/KK_FDAkannada.pdf`
  - Addenda (01.12.2026): `https://cetonline.karnataka.gov.in/keawebentry456/gpcfdasdarpc2026/rpcfdakannada.pdf`, `https://cetonline.karnataka.gov.in/keawebentry456/gpcfdasdakk2026/kkfdakannada.pdf`
  - Corrigenda (01.12.2026): `https://cetonline.karnataka.gov.in/keawebentry456/gpcfdasdarpc2026/rpc1kannada.pdf`, `https://cetonline.karnataka.gov.in/keawebentry456/gpcfdasdakk2026/kk1kannada.pdf`
  - Revised Kannada Test Schedule (11.12.2026): `https://cetonline.karnataka.gov.in/keawebentry456/gpcfdasdakk2026/KAN_EXAM_SCH_11122026kannada.pdf`
- **Decision — `dropped_policy: "exclude"`:** Options: omit, `award_all`, `exclude`, `award_if_attempted`. Choice: `"exclude"`. Reason: Verified verbatim from Point 6 (adding Special Instruction XII) in both 01.12.2026 addenda (`FDA_RPC_Addendum_01122026.pdf` p. 2, `FDA_KK_Addendum_01122026.pdf` p. 2) — questions recommended for grace marks by subject experts are excluded from evaluation (`ಸದರಿ ಪ್ರಶ್ನೆಯನ್ನು ಹೊರತುಪಡಿಸಿ ಮೌಲ್ಯಮಾಪನ ಮಾಡಲಾಗುವುದು`).
- **Decision — `multiple: "wrong"`:** Options: `wrong` (-0.25), `zero` (0). Choice: `"wrong"`. Reason: Notifications (§12) require selecting only 1 option and penalize wrong/unshaded items (`-0.25`), but are silent on double-shading. `"wrong"` is chosen conservatively for mock-test discipline while noting secondary KEA scanner guidance claims `"zero"`; verify against exam-day OMR instructions.
- **Decision — Paper 2 split `35/35/30`:** Options: single combined 100-Q section vs 35/35/30 split. Choice: 35 General Kannada / 35 General English / 30 Computer Knowledge. Reason: Official notifications name the three subjects totaling 100 Q / 100 M / 120 min without fixing a split; 35/35/30 matches observed KEA Group-C papers (2023–2026) and supports subject-wise mock generation. Documented as non-mandated in `Exam_Brief.md` and `Discrepancy_Log.md` (D-03).
- **Decision — `blank: 0` with OMR 5th-circle note:** Options: `blank: -0.25` vs `blank: 0`. Choice: `0` (representing a properly shaded 5th circle during the extra 5 min after the final bell), with explicit note in `exam_config.json`, `Exam_Brief.md`, and `Discrepancy_Log.md` that leaving all 5 circles unshaded deducts `-0.25`.
- **Decision — Stable syllabus IDs:** 18 lines (`P1-1.1`–`P1-1.15` preserving exact official `(a)`–`(o)` order including both `(h)` and `(o)`, plus `P2-1.1`–`P2-3.1`).
