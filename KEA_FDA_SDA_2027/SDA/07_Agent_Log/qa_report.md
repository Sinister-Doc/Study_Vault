# QA Report — KEA Karnataka SDA 2026–27 Vault

**Date:** `2026-12-30` | **Status:** **PASS (0 lint errors, 0 lint warnings, 0 missing syllabus lines)**

## Checks Run & Results
| Check | Command / Tool | Result |
|---|---|---|
| **Exam Config Schema** | `examkit.py validate config` | **`config: OK`** (omr-style, -0.25 wrong, 5th circle 0, `dropped_policy: "exclude"`, P2 35/35/30 baseline) |
| **Syllabus Lock Schema** | `examkit.py validate syllabus` | **`syllabus: OK`** (11 official lines: `P1-1.1`–`P1-1.8`, `P2-1.1`–`P2-3.1`) |
| **Traceability Matrix** | `examkit.py traceability --overwrite` | **`11 lines: covered 11, partial 0, missing 0`** |
| **Vault Lint** | `examkit.py lint --profile prep --all` | **`37 markdown files, 12 notes checked -> 0 error(s), 0 warning(s)`** |
| **Question Bank Schema** | `examkit.py validate bank` | **`bank: OK`** (989 single-key Qs: 974 verbatim PYQs + 15 cited 2026 expected; 17 genuine dual-key PYQs moved intact to `05_Resources/PYQ_Archive/pyq_raw_sda.json`) |
| **Mock Engine Selftest** | `examkit.py selftest` | **`32 passed, 0 failed, 1 skipped`** |
| **Offline Mocks Built** | `examkit.py build-mock` | **12 HTML mocks** (2 Full P1, 2 Full P2, 8 Subject), **0 warnings / 0 shortfalls** across all 12 manifests |
| **YouTube & Source Links** | `examkit.py link-check` | **20/20 SDA YouTube URLs `HTTP 200`** (zero notification/apply videos) |
| **Independent Fact-Check** | Verifiers #1, #2, #4, #5 | All 11 SDA study notes audited live on `2026-12-30` (see `fact_check_ledger.md` & `../FDA/07_Agent_Log/`) |
| **Offline Visual Assets** | Pillow + visual inspection | **10 Wikimedia Commons PNG maps + 2 Nano Banana JPG infographics** synced locally in `03_Notes/assets/` |

## Fixes Applied During QA
1. Added frontmatter to `03_Notes/assets/SOURCES_AND_CREDITS.md` (with `syllabus_refs: [P1-1.5]`) so lint passes with 0 errors.
2. Moved `pyq_raw_sda.json` (containing 17 genuine KEA dual-key revised answers) from `Question_Bank/` to `PYQ_Archive/` so `Question_Bank/question_bank.json` stays 100% single-answer valid while keeping every verbatim PYQ untouched.
3. Synced all 2026 CA fixes (`HDR 2026 = 127/0.700`, `Henley Oct 2026 = 84`, `107th Amend Act`, `Keralam Act`, `VB–G RAM G BE ₹95,692.31 cr`, `60th Jnanpith Jul 2026`, `S. L. Bhyrappa 1931–2025`, `Rajendra N. Shah` 97th Amend caveat).

## Capability Degradations & Open Flags
- **Mermaid CLI headless render (`--mermaid-cli`):** Missing cached `chrome-headless-shell`; static Mermaid checks ran via `examkit.py lint` (0 errors, 0 warnings).
- **Manual browser mock test:** Not run visually; relied on `examkit.py selftest` (`node --check` JS validation passed).
- **Double-shading (`multiple`) penalty:** Official KEA PDFs are silent; set conservatively to `"wrong"` (`-0.25`). Check physical OMR booklet instructions on exam day.
- **Parking lot:** Shared open items tracked in `../FDA/07_Agent_Log/_Unverified_Parking_Lot.md` (none asserted in notes).


---

## Round-2 Deep Supplements & Pointer Maps QA (`2026-12-30` evening)
- **Added 2 PUC-level supplements:** `SDA_World_Geography_Basics.md` (`24/24` inline pins) & `SDA_Karnataka_Economic_Survey_2025_26_Highlights.md` (aligned to DES PDF + Govinda Rao 31 Jan 2026 + Vision 2037 `$390–420B`).
- **Enhanced 2 existing notes** (`SDA_Geography_India_and_Karnataka.md`, `SDA_Karnataka_Environment_and_Development.md`) with all 4 annotated pointer maps placed inline beside matching `[Pin ...]` tables.
- **Added 1 new lean topic-drill mock** (`SDA_Deep_Drill_Geo_Hist_EconSurvey.html`, 25 Qs, 30 min, `omr-style`, `deep_drill_bank.json` `bank: OK`); **all 12 original HTML mocks untouched**.
- **Final Automated Checks:** `traceability`: **11/11 covered, 0 missing** · `lint --profile prep --all`: **40 md files, 14 notes checked → 0 error(s), 0 warning(s)**.
