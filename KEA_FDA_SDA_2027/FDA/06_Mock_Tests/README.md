# Offline Mock Tests — KEA FDA 2026–27

Built with `examkit.py build-mock` from `02_Syllabus_and_Pattern/exam_config.json` and the validated single-answer bank `05_Resources/Question_Bank/question_bank.json` (**814 questions**: **794** verbatim bilingual KEA PYQs + **20** triple-verified 2026 KPSC/UPSC-style expected questions).

## How to Open & Use
- Double-click any `.html` file below — runs **100% offline** in any browser (no internet, CDN, or login needed).
- **Mode:** `omr-style` (question paper + separate OMR bubble sheet, **+1** correct, **−0.25** wrong, exact countdown timer, auto-save on refresh, per-subject score breakdown, and review showing official source + explanation).
- **Exam-day reminder:** KEA adds a **5th "not attempted" circle** with **5 extra minutes** after the final bell — leaving all 5 circles blank deducts **−0.25**!
- **Zero within-track reuse:** Tracked via `used_ids.json` — `Full_P1` v1/v2/v3 never repeat questions among themselves, `Full_P2` v1/v2 never repeat, and each subject's v1/v2 pair never repeats. Subject mocks draw independently from the full paper pool (so some items may overlap with full mocks). **0 warnings, 0 shortfalls** across all 13 `.manifest.json` files.

## Full-Length Mocks (Simulating Official 100 Q / 120 Min Papers)
| File | Paper | Questions | PYQ | Expected (2026 CA/Analytical) | Duration |
|---|---|---:|---:|---:|---:|
| `FDA_Full_P1_v1.html` | Paper 1 (GK) | 100 | 80 | 20 | 120 min |
| `FDA_Full_P1_v2.html` | Paper 1 (GK) | 100 | 100 | 0 | 120 min |
| `FDA_Full_P1_v3.html` | Paper 1 (GK) | 100 | 100 | 0 | 120 min |
| `FDA_Full_P2_v1.html` | Paper 2 (35 Kan + 35 Eng + 30 Comp) | 100 | 100 | 0 | 120 min |
| `FDA_Full_P2_v2.html` | Paper 2 (35 Kan + 35 Eng + 30 Comp) | 100 | 100 | 0 | 120 min |

## Subject-Wise Mocks (2 Distinct Versions per Subject)
| File | Subject | Questions | PYQ | Expected | Duration |
|---|---|---:|---:|---:|---:|
| `FDA_General_Knowledge_v1.html` | General Knowledge | 50 | 35 | 15 | 60 min |
| `FDA_General_Knowledge_v2.html` | General Knowledge | 50 | 45 | 5 | 60 min |
| `FDA_General_Kannada_v1.html` | General Kannada | 34 | 34 | 0 | 40 min |
| `FDA_General_Kannada_v2.html` | General Kannada | 34 | 34 | 0 | 40 min |
| `FDA_General_English_v1.html` | General English | 35 | 35 | 0 | 40 min |
| `FDA_General_English_v2.html` | General English | 35 | 35 | 0 | 40 min |
| `FDA_Computer_Knowledge_v1.html` | Computer Knowledge | 29 | 29 | 0 | 35 min |
| `FDA_Computer_Knowledge_v2.html` | Computer Knowledge | 30 | 30 | 0 | 35 min |

> **Note on question counts:** Kannada v1/v2 use 34 (leaving 70 spare for future v3/v4) and Computer v1 uses 29 (119 single-key total; 30 for v2). One genuine KEA dual-key PYQ (`2025_KLC_Asst_JrAsst_Mar_P2-Q072`) is preserved in `pyq_raw_fda.json` and `05_Resources/PYQ_Archive/`.
> **Note on expected questions:** In `FDA_Full_P1_v1` (20 expected) and `FDA_General_Knowledge_v1` (15 expected, 30%), the expected items cover triple-verified **2026 Current Affairs**, **107th Amendment Act 2026**, **UNDP HDR 2026**, **VB–G RAM G Act, 2025 (in force 1 Jul 2026)**, **Nobel/Padma 2026**, and **Karnataka Budget 2026-27** in the exact 2026 KEA statement/chronological/match-the-following style.


## Added Deep Textbook Drill Mock (Original 13 Mocks Untouched)
| File | Scope | Questions | PYQ | Expected (Triple-Verified Deep Notes) | Duration |
|---|---|---:|---:|---:|---:|
| `FDA_Deep_Drill_Hist_Geo_Polity_EconSurvey.html` | KA/IN History, World Geo (Pin maps), Polity (2026 Acts/SC/371J), Econ Survey 2025–26 & Dec 2026 RBI/MoSPI | 40 | 0 | 40 | 45 min |

> Built from `05_Resources/Question_Bank/deep_drill_bank.json` using the exact same lean, offline, single-file `omr-style` template. None of the 13 original HTML mocks were modified.
