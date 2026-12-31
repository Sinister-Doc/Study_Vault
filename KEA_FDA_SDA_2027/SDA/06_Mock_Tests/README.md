# Offline Mock Tests — KEA SDA 2026–27

Built with `examkit.py build-mock` from `02_Syllabus_and_Pattern/exam_config.json` and the validated single-answer bank `05_Resources/Question_Bank/question_bank.json` (**989 questions**: **974** verbatim bilingual KEA PYQs + **15** triple-verified 2026 expected questions).

## How to Open & Use
- Double-click any `.html` file below — runs **100% offline** in any browser (no internet, CDN, or login needed).
- **Mode:** `omr-style` (question paper + separate OMR bubble sheet, **+1** correct, **−0.25** wrong, exact countdown timer, auto-save on refresh, per-subject score breakdown, and review showing official source + explanation).
- **Exam-day reminder:** KEA adds a **5th "not attempted" circle** with **5 extra minutes** after the final bell — leaving all 5 circles blank deducts **−0.25**!
- **Zero within-track reuse:** Tracked via `used_ids.json` — `Full_P1` v1/v2 never repeat questions among themselves, `Full_P2` v1/v2 never repeat, and each subject's v1/v2 pair never repeats. Subject mocks draw independently from the full paper pool (so some items may overlap with full mocks). **0 warnings, 0 shortfalls** across all 12 `.manifest.json` files.

## Full-Length Mocks (Simulating Official 100 Q / 120 Min Papers)
| File | Paper | Questions | PYQ | Expected (2026 CA) | Duration |
|---|---|---:|---:|---:|---:|
| `SDA_Full_P1_v1.html` | Paper 1 (GK) | 100 | 85 | 15 | 120 min |
| `SDA_Full_P1_v2.html` | Paper 1 (GK) | 100 | 100 | 0 | 120 min |
| `SDA_Full_P2_v1.html` | Paper 2 (35 Kan + 35 Eng + 30 Comp) | 100 | 100 | 0 | 120 min |
| `SDA_Full_P2_v2.html` | Paper 2 (35 Kan + 35 Eng + 30 Comp) | 100 | 100 | 0 | 120 min |

## Subject-Wise Mocks (2 Distinct Versions per Subject)
| File | Subject | Questions | PYQ | Expected | Duration |
|---|---|---:|---:|---:|---:|
| `SDA_General_Knowledge_v1.html` | General Knowledge | 50 | 35 | 15 | 60 min |
| `SDA_General_Knowledge_v2.html` | General Knowledge | 50 | 50 | 0 | 60 min |
| `SDA_General_Kannada_v1.html` | General Kannada | 35 | 35 | 0 | 40 min |
| `SDA_General_Kannada_v2.html` | General Kannada | 35 | 35 | 0 | 40 min |
| `SDA_General_English_v1.html` | General English | 35 | 35 | 0 | 40 min |
| `SDA_General_English_v2.html` | General English | 35 | 35 | 0 | 40 min |
| `SDA_Computer_Knowledge_v1.html` | Computer Knowledge | 30 | 30 | 0 | 35 min |
| `SDA_Computer_Knowledge_v2.html` | Computer Knowledge | 30 | 30 | 0 | 35 min |

> **Note:** 17 genuine KEA dual-key PYQ items (revised keys accepting 2 options) are preserved in `pyq_raw_sda.json` and `05_Resources/PYQ_Archive/` and excluded from the single-answer mock bank so scoring stays exact.


## Added Deep Supplement Drill Mock (Original 12 Mocks Untouched)
| File | Scope | Questions | PYQ | Expected (Triple-Verified Deep Notes) | Duration |
|---|---|---:|---:|---:|---:|
| `SDA_Deep_Drill_Geo_Hist_EconSurvey.html` | World Geo (Pin maps), India/KA Geography, KA History, Polity 2026 & Econ Survey 2025–26 | 25 | 0 | 25 | 30 min |

> Built from `05_Resources/Question_Bank/deep_drill_bank.json` using the exact same lean, offline, single-file `omr-style` template. None of the 12 original HTML mocks were modified.
