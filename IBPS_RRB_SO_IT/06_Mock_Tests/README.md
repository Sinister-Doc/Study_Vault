# Mock tests — IBPS RRB Officer Scale-II (IT Officer) [CRP-RRBs-XV]

> **Vault Navigation**: [[00_START_HERE|Start Here]] · [[01_Study_Plan|Study Plan]] · [[Exam_Brief|Exam Brief]] · [[PYQ_Analysis|PYQ Analysis]] · [[qa_report|QA Audit Report]]

Offline, self-contained **Computer-Based Test (CBT)** HTML mock tests generated directly from `05_Resources/Question_Bank/question_bank.json` (`2,156` verified questions) and `02_Syllabus_and_Pattern/exam_config.json`. Works offline in any desktop or mobile browser with persistent local progress saving (`localStorage`), section palette, mark-for-review, pause/resume timer, exact negative marking (`-0.25` for 1-mark questions; `-0.125` for 0.5-mark questions), and full solution/source review after submission.

## 1. Full-Length CBT Mocks (`240` Questions | `200` Marks | `150` Minutes)

All three full-length mocks mirror the exact official IBPS RRB Officer Scale-II (IT Officer) 6-section structure (`720` distinct questions across v1–v3 with **zero overlap** tracked via `used_ids.json`):

| File | Link | Pattern Breakdown | Composition | Expected Share | Warnings |
|---|---|---|---|---|---|
| `Full_Scale2_IT_v1.html` | [Open Full Mock v1](Full_Scale2_IT_v1.html) | 6 sections × 40 Qs (150m, 200M) | 168 PYQ + 72 expected | 30.0% | None |
| `Full_Scale2_IT_v2.html` | [Open Full Mock v2](Full_Scale2_IT_v2.html) | 6 sections × 40 Qs (150m, 200M) | 168 PYQ + 72 expected | 30.0% | None |
| `Full_Scale2_IT_v3.html` | [Open Full Mock v3](Full_Scale2_IT_v3.html) | 6 sections × 40 Qs (150m, 200M) | 185 PYQ + 55 expected | 22.9% | None |

### Official Marks & Timing Reference inside Full Mocks

| Section | Qs | Marks | Penalty / Wrong Q | Recommended Max Clock | Score Yield |
|---|---|---|---|---|---|
| **Professional Knowledge (IT)** | 40 | 40 | `-0.25` | 30 min | 1.33 marks/min |
| **Reasoning** | 40 | 40 | `-0.25` | 30 min | 1.33 marks/min |
| **Financial Awareness** | 40 | 40 | `-0.25` | 15 min | **2.67 marks/min** |
| **English Language** *(or Hindi)* | 40 | 20 | `-0.125` | 30 min | 0.67 marks/min |
| **Computer Knowledge** | 40 | 20 | `-0.125` | 15 min | 1.33 marks/min |
| **Quantitative Aptitude & DI** | 40 | 40 | `-0.25` | 30 min | 1.33 marks/min |

## 2. Subject-Wise Sectional CBT Mocks (`40` Questions | `25` Minutes each)

Two zero-overlap versions (`80` distinct questions per section) for targeted weak-area drills:

| Subject | Version 1 (`28 PYQ + 12 expected`) | Version 2 (`28 PYQ + 12 expected`) | Target Timing Tip |
|---|---|---|---|
| **Professional Knowledge (IT)** | [Subject_IT_v1.html](Subject_IT_v1.html) | [Subject_IT_v2.html](Subject_IT_v2.html) | Finish within 25–30 min |
| **Financial Awareness** | [Subject_FA_v1.html](Subject_FA_v1.html) | [Subject_FA_v2.html](Subject_FA_v2.html) | Aim to finish in **12–15 min** |
| **Computer Knowledge** | [Subject_CK_v1.html](Subject_CK_v1.html) | [Subject_CK_v2.html](Subject_CK_v2.html) | Aim to finish in **12–15 min** |
| **Reasoning** | [Subject_Reasoning_v1.html](Subject_Reasoning_v1.html) | [Subject_Reasoning_v2.html](Subject_Reasoning_v2.html) | Skip 5-var deadlocks; hit 30 min budget |
| **Quantitative Aptitude & DI** | [Subject_Quant_v1.html](Subject_Quant_v1.html) | [Subject_Quant_v2.html](Subject_Quant_v2.html) | Clear Simplification/Quadratics + DI first |
| **English Language** | [Subject_English_v1.html](Subject_English_v1.html) | [Subject_English_v2.html](Subject_English_v2.html) | Accuracy over guesses (`0.5M` Qs) |

## 3. How to Use

1. **Open any `.html` file directly** in Chrome, Edge, Firefox, or Brave (double-click or serve locally); no internet connection is needed.
2. **Test Controls**: Use **Save & Next**, **Mark for Review & Next**, **Clear Response**, and the clickable **Question Palette** (Visited/Answered/Marked/Unvisited).
3. **Resuming**: Your in-progress answers and remaining time save automatically to browser `localStorage` per mock file.
4. **Post-Submit Review**: After submitting, review **Section-wise Scorecards**, accuracy %, negative marks lost, correct answers, and explanations/sources for every question.
