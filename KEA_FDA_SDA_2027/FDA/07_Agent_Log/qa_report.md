# QA Report — KEA Karnataka FDA 2026–27 Vault

**Date:** `2026-12-30` | **Status:** **PASS (0 lint errors, 0 lint warnings, 0 missing syllabus lines)**

## Checks Run & Results
| Check | Command / Tool | Result |
|---|---|---|
| **Exam Config Schema** | `examkit.py validate config` | **`config: OK`** (omr-style, -0.25 wrong, 5th circle 0, `dropped_policy: "exclude"`, P2 35/35/30 baseline) |
| **Syllabus Lock Schema** | `examkit.py validate syllabus` | **`syllabus: OK`** (18 official lines: `P1-1.1`–`P1-1.15`, `P2-1.1`–`P2-3.1`) |
| **Traceability Matrix** | `examkit.py traceability --overwrite` | **`18 lines: covered 18, partial 0, missing 0`** |
| **Vault Lint** | `examkit.py lint --profile prep --all` | **`52 markdown files, 24 notes checked -> 0 error(s), 0 warning(s)`** |
| **Question Bank Schema** | `examkit.py validate bank` | **`bank: OK`** (814 single-key Qs: 794 verbatim PYQs + 20 cited 2026 expected; 1 dual-key PYQ moved intact to `05_Resources/PYQ_Archive/pyq_raw_fda.json`) |
| **Mock Engine Selftest** | `examkit.py selftest` | **`32 passed, 0 failed, 1 skipped`** (`build-review` template not shipped in prep skill) |
| **Offline Mocks Built** | `examkit.py build-mock` | **13 HTML mocks** (3 Full P1, 2 Full P2, 8 Subject), **0 warnings / 0 shortfalls** across all 13 manifests |
| **YouTube & Source Links** | `examkit.py link-check` | **20/20 FDA YouTube URLs `HTTP 200`** (zero notification/apply videos); 4 `.gov.in` portals hit local TLS issuer error in bare Python curl but verified live via Jina/search |
| **Independent Fact-Check** | 5 Independent Verifiers (none wrote what they audited) | **`350` claim clusters audited across FDA + SDA: `284` confirmed, `66` corrected in place, `0` newly parked** |
| **Offline Visual Assets** | Pillow + visual inspection | **10 Wikimedia Commons PNG maps + 2 Nano Banana JPG infographics** synced locally in `03_Notes/assets/` |

## Fixes Applied During QA
1. Added frontmatter to `03_Notes/assets/SOURCES_AND_CREDITS.md` (with `syllabus_refs: [P1-1.3]`) so lint passes cleanly with zero errors.
2. Moved `pyq_raw_fda.json` (containing 1 genuine KEA dual-key revised answer `C/D`) from `Question_Bank/` to `PYQ_Archive/` so `Question_Bank/question_bank.json` stays 100% single-answer valid while preserving every verbatim PYQ untouched.
3. Corrected 66 claims across 5 independent audits — top catches: **UNDP HDR 2026** (`127 / 0.700`), **Henley Oct 2026** (`84`), **Constitution 107th Amendment Act 2026** (enacted 12 Dec 2026), **Kerala → Keralam Act No. 18** (eff. 25 Aug 2026), **Form 7A = Section 77A**, **`FRUITS` = 22 Dec 2020**, **IT Act Sec 43 cap removed**, **`Ctrl+Shift+F6` reversed**, **Kriya Samasa dominant word**, **Naik Commission actual household/cost figures**, **WHO 1999 vs 2009 night noise**, **2 misattributed PIB URLs removed**.
4. Clarified `06_Mock_Tests/README.md` so non-reuse claims match exact `--used` per-track scoping.

## Capability Degradations & Open Flags
- **Mermaid CLI headless render (`--mermaid-cli`):** `mmdc` is installed globally, but its cached `chrome-headless-shell` binary is missing on disk; structural Mermaid validation ran via `examkit.py lint` (0 errors, 0 warnings), and no global browser install was performed per workspace rules.
- **Manual browser click-through of HTML mocks:** Not executed in a headless browser session; relied on `examkit.py selftest` (which passed `node --check` JS parsing + full mock build validation).
- **Double-shading (`multiple`) penalty:** Official KEA PDFs are silent on double-shading; configured conservatively as `"wrong"` (`-0.25`) in `exam_config.json`. Confirm against the physical OMR booklet instructions on exam day.
- **Parked items (unverifiable / pending as of `2026-12-30`):** See `_Unverified_Parking_Lot.md` (7 remaining items, e.g., rescheduled Karnataka Ratna ceremony date, post-Aug 2026 CVC, unannounced Sahitya Akademi 2026 / 61st Jnanpith / NSA 2026 editions — none asserted in any note).
- **Third Nano Banana infographic (`Computer Knowledge`):** Hit temporary server `503` capacity error; covered instead with clean Mermaid diagrams (Memory Hierarchy pyramid + OSI 7-Layer stack) inside `Computer_Knowledge_Complete.md`.
