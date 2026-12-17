---
title: MS Office Suite Word Excel PowerPoint
syllabus_refs: [P1-5.4]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources: [https://www.ibps.in/wp-content/uploads/CRP-RRBs-XV-notification_Revised.pdf, https://www.bankersadda.com/wp-content/uploads/multisite/2025/12/09183310/IBPS-RRB-Computer-Capsule-2025-PO-and-Clerk.pdf, https://www.adda247.com/jobs/ibps-rrb-previous-year-question-paper/, https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/, https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus]
priority: high
---

# MS Office Suite Word Excel PowerPoint

> [!exam-focus]
> **How this topic is tested**: MS Office (Word, Excel, PowerPoint, Access) is the **highest-weightage unit** in Computer Knowledge, typically contributing **10–12 questions out of 40** (*estimate, derived from 2023–2025 IBPS RRB PO/Clerk Mains PYQs*). In the Dec 28, 2025 RRB PO Mains & Clerk Mains papers alone, IBPS tested non-contiguous Excel sums (`=SUM(A2,A4)`), PowerPoint blank slide default placeholders (`2`), Excel `MOD()` and `Alt` menu bar shortcuts, `Macros` tab placement (NOT under Insert), Word `Strikethrough`, `Ctrl+H`, `Ctrl+B/I/E`, `Review -> Translate`, and `Insert -> Symbols`. Note also that **MS Paint** is a Windows utility, NOT part of Microsoft Office 365.

## Core explanation

### 1. Application Limits and Defaults Comparison

| Property | MS Word (`.docx`) | MS Excel (`.xlsx`) | MS PowerPoint (`.pptx`) |
|---|---|---|---|
| **Legacy Extension (`97–2003`)** | `.doc` (Template: `.dotx`) | `.xls` (Macro-enabled: `.xlsm`) | `.ppt` (Slideshow: `.ppsx`) |
| **Zoom Range** | **`10%` to `500%`** | **`10%` to `400%`** | **`10%` to `400%`** |
| **Default Orientation** | Portrait | Portrait (sheet grid) | **Landscape** |
| **Grid / Min-Max Limits** | Min table: **`1 Row × 1 Col`**; Font list `8–72 pt` (manual `1–1638 pt`) | **`1,048,576` Rows × `16,384` Columns (`A` to `XFD`)** *(2003: `65,536 × 256` to `IV`)* | **2 default text placeholders** on default blank/title slide (Title + Subtitle) |
| **Default File Name** | `Document1` | `Book1` (default 1 worksheet in modern Office) | `Presentation1` |

### 2. Microsoft Word (`.docx`)

MS Word is a full-featured word processor built for letters, reports, resumes, and formatted text documents.

- **Ribbon Tabs (`9` Tabs)**:
  - **File (Backstage View)**: New, Open, Save (`Ctrl+S`), Save As (`F12`), Print (`Ctrl+P`), Export to PDF.
  - **Home**: Clipboard (Cut `Ctrl+X` moves selection to clipboard; Copy `Ctrl+C`; **Format Painter** copies formatting via `Ctrl+Shift+C` and applies via `Ctrl+Shift+V`), Font (**Strikethrough** draws a line through the middle of text; Subscript `Ctrl+=`; Superscript `Ctrl+Shift++`), Paragraph alignments (`Ctrl+L/E/R/J`), Styles, Editing (`Find`/`Replace`).
  - **Insert**: Cover Page, Table (min `1×1`), Pictures, Shapes, Links (`Ctrl+K` Hyperlink), **Header & Footer** (top vs bottom repeating page areas), Page Number, Symbols.
  - **Design**: Themes, **Watermark** (faint background text/image), Page Color, Page Borders.
  - **Layout**: Margins (**Gutter Margin** adds extra space on binding side), Orientation (Portrait vs Landscape), **Page Sizes** (`A5 [5.83"×8.27"] < A4 [8.27"×11.69"] < Legal [8.5"×14"]`), Columns, Page/Section Breaks.
  - **References**: Table of Contents, **Footnotes** (bottom of page) & Endnotes (end of doc), **Insert Citation** & Bibliography, Captions.
  - **Mailings**: **Mail Merge** — merges one **Main Document** (template letter/labels) with a **Data Source** (Excel/CSV/Access recipient list) to generate personalized bulk output.
  - **Review**: Spelling & Grammar (`F7`), Thesaurus (`Shift+F7`), Word Count, **Translate** (document translation), Comments, **Track Changes**, Protect Document.
  - **View**: Read Mode, **Print Layout** (default WYSIWYG view), Web Layout, Outline, Draft, Ruler, Gridlines, Zoom (`10%–500%`), **Macros**.

#### High-Yield MS Word Shortcuts

| Shortcut | Action | Shortcut | Action |
|---|---|---|---|
| `Ctrl + B` / `I` / `U` | Bold / Italic / Underline | `Ctrl + Enter` | Insert **Page Break** (`Shift+Enter` = Line Break) |
| `Ctrl + L` / `E` / `R` / `J` | Align Left / **Center** / Right / Justify | `Ctrl + Home` / `Ctrl + End` | Jump to **start** / **end** of document |
| `Ctrl + F` / `Ctrl + H` / `Ctrl + G` | Find (Navigation) / **Find & Replace** / Go To | `Ctrl + ]` / `Ctrl + [` | Increase / decrease font size by **1 pt** |
| `Ctrl + K` | Insert **Hyperlink** | `Ctrl + Shift + >` / `<` | Increase / decrease font size by list step |
| `Ctrl + Spacebar` | **Clear all character formatting** | `Shift + F3` | Toggle **Change Case** (UPPER / lower / Title) |
| `Ctrl + M` / `Ctrl + T` | Increase Indent / Hanging Indent | `Ctrl + Backspace` / `Delete` | Delete 1 **word** left / right |

### 3. Microsoft Excel (`.xlsx`)

An Excel **Workbook** contains one or more **Worksheets**, where columns are labeled alphabetically (`A` to `XFD` = **16,384** columns) and rows numerically (`1` to **`1,048,576`**). The intersection of a row and column is a **Cell** (identified like `B3`, max **32,767 characters** per cell); the **Name Box** shows the active cell address while the **Formula Bar** shows and edits its underlying formula.

- **Key Spreadsheet Tools**:
  - **Freeze Panes (`View` tab)**: Locks top rows or left columns so headers stay visible while scrolling.
  - **Wrap Text (`Home` tab)**: Wraps long cell text onto multiple lines inside the same cell instead of clipping/overflowing.
  - **Merge & Center**: Combines selected adjacent cells into one larger centered cell.
  - **Macros (`View` or `Developer` tab)**: Automates repetitive tasks via VBA scripts (**NOT located under the `Insert` tab**; `Alt+F8` opens the Macro dialog).
  - **Tab Activation**: Pressing **`Alt`** activates KeyTips to access Ribbon / Menu Bar options via keyboard.
- **Formulas & Cell Referencing**: Every formula must begin with **`=`**.
  - **Colon `:` vs Comma `,` Trap**: `=SUM(A2:A4)` sums the contiguous range `A2 + A3 + A4`, whereas **`=SUM(A2,A4)`** sums **ONLY cells `A2` and `A4`**, skipping `A3`! (`=ADD()` does NOT exist in Excel).
  - **Ampersand `&`**: Concatenates text strings from two or more cells (`=A1 & " " & B1`).
  - **Cell Reference Types (`F4` cycles through modes)**:
    - **Relative (`A1`)**: Adjusts dynamically when copied across rows/columns.
    - **Absolute (`$A$1`)**: Dollar `$` locks both column and row permanently.
    - **Mixed (`$A1` or `A$1`)**: Locks either only the column or only the row.
    - **3-D Reference (`Sheet1:Sheet3!A1`)**: References the same cell across multiple worksheets.

#### Essential Excel Functions & Error Codes

| Function | Exact Behavior & Exam Notes | Common Formula Error | Meaning |
|---|---|---|---|
| `SUM(r)` / `AVERAGE(r)` | Adds values / computes arithmetic mean (ignores text) | `#DIV/0!` | Division by zero or empty cell |
| `COUNT(r)` vs `COUNTA(r)` | `COUNT` counts **numbers only**; `COUNTA` counts **all non-empty cells** | `#VALUE!` | Wrong operand data type (e.g., adding text) |
| `MIN(r)` / `MAX(r)` | Returns smallest / largest numeric value in range | `#NAME?` | Unrecognized function name typo (e.g., `=ADD()`) |
| `MOD(num, div)` vs `QUOTIENT` | **`MOD`** returns **remainder**; `QUOTIENT` returns integer division part | `#REF!` | Invalid/deleted cell reference |
| `IF(cond, t, f)` / `SUMIF` | Branching logic / conditional summation | `#N/A` | Lookup (`VLOOKUP`/`MATCH`) value not found |
| `VLOOKUP(val, tbl, col, [exact])` | Searches **first (leftmost) column** vertically, returns value from `col` | `#NUM!` | Invalid numeric argument (e.g., `SQRT(-1)`) |
| `HLOOKUP` / `MATCH` | Searches top row horizontally / returns relative index position | `###` | Column is **too narrow** to display number/date |
| `NOW()` vs `TODAY()` | `NOW()` returns current **date + time**; `TODAY()` returns **date only** | — | — |
| `EXACT(s1, s2)` | Case-sensitive string equality check (`TRUE`/`FALSE`) | — | — |

#### High-Yield MS Excel Shortcuts

| Shortcut | Action | Shortcut | Action |
|---|---|---|---|
| **`F2`** | **Edit active cell** contents | **`Ctrl + ;`** | Insert **current Date** |
| **`F4`** | Toggle `$` absolute/mixed/relative reference | **`Ctrl + Shift + ;`** | Insert **current Time** |
| **`Alt + =`** | Insert **AutoSum** (`=SUM(...)`) | **`Ctrl + 1`** | Open **Format Cells** dialog |
| **`Ctrl + 9`** / **`Ctrl + 0`** | **Hide** selected Rows / Columns | **`Ctrl + Space`** / **`Shift + Space`** | Select entire **Column** / **Row** |
| **`Ctrl + F6`** | Switch to next open **Workbook** window | **`Alt + F8`** | Open / run **Macros** dialog |
| **`Ctrl + ` ` ` (grave)** | Toggle between showing values & **formulas** | **`Ctrl + Home`** / **`Ctrl + End`** | Jump to `A1` / lowest-right used cell |

### 4. Microsoft PowerPoint (`.pptx`) and Microsoft Access (`.accdb`)

```mermaid
flowchart LR
  SUI["MS Office Suite"] --> WRD["Word (.docx): Zoom 10-500%, Mail Merge, Ctrl+H/E/Enter"]
  SUI --> XLS["Excel (.xlsx): 1048576 x 16384 XFD, =SUM(A2,A4), $A$1, F2"]
  SUI --> PPT["PowerPoint (.pptx): Zoom 10-400%, 2 Placeholders, Ctrl+M, F5"]
  SUI --> ACC["Access (.accdb): Tables, Queries, Forms, Reports"]
```

The suite map contrasts the four primary Microsoft Office applications across formats, structural limits, and signature shortcuts. Knowing exact boundaries—Word's 500% zoom versus Excel/PowerPoint's 400%, Excel's `1,048,576 × 16,384` grid, and PowerPoint's `Ctrl+M` new-slide rule versus `Ctrl+N` new-presentation—eliminates cross-application confusion under 22-second question pacing.

#### MS PowerPoint Core Mechanics & Shortcuts

- **Blank / Default Slide Placeholders**: Opening a fresh PowerPoint presentation or blank title slide presents **2 default text placeholders** ("Click to add title" and "Click to add subtitle").
- **Slide Master (`View` tab)**: Master template controlling global fonts, headers, logos, and background styles across all slides simultaneously.
- **Transitions vs Animations**: **Transitions** apply visual effects *between* slides when advancing; **Animations** move individual elements *within* a single slide.
- **Views**: Normal (default editing), Outline View, **Slide Sorter** (thumbnail grid for reordering), Notes Page, Reading View.
- **Critical Shortcuts**: **`Ctrl + M`** (Insert **New Slide** — NOT `Ctrl+N`, which opens a new presentation!), **`Ctrl + D`** (Duplicate selected slide/object), **`F5`** (Start Slide Show from **Slide 1**), **`Shift + F5`** (Start Slide Show from **Current Slide**), `Esc` (End Slide Show), `B` / `W` (Black/White screen pause during presentation).

#### MS Access (Desktop RDBMS)

- **MS Access** (`.accdb` / legacy `.mdb`) is a desktop Relational Database Management System built around four core objects: **Tables** (store records/tuples in rows and fields/attributes in columns, anchored by a **Primary Key**), **Queries** (SQL/graphical filtering), **Forms** (user-friendly data-entry UI), and **Reports** (formatted summaries ready to print).

## Mnemonics

- **Word Alignment `L-E-R-J`**: `Ctrl+L` (Left), **`Ctrl+E`** (c**E**nter — `Ctrl+C` is Copy!), `Ctrl+R` (Right), `Ctrl+J` (Justify).
- **PowerPoint `Ctrl+M` vs `Ctrl+N`**: `Ctrl+M` = **M**ore slides (new slide); `Ctrl+N` = **N**ew presentation file.
- **Slide Show `F5` vs `Shift+F5`**: **`F5`** = **F**irst slide; **`Shift+F5`** = **S**tart from current **S**lide.
- **Excel Grid Limit**: Rows = **$2^{20} = 1,048,576$**; Columns = **$2^{14} = 16,384$ (`XFD`)**.
- **Excel Sum `:` vs `,`**: **Colon (`:`)** = **C**ontinuous block (`A2:A4`); **Comma (`,`)** = **C**herry-picked individual cells (`A2,A4`).

## Related notes

- [[Operating Systems Extensions and Shortcuts]]
- [[Computer Fundamentals Hardware and Memory]]
- [[DBMS and SQL Fundamentals]]
- [[Networking Internet Ports and Cyber Hygiene]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (`2025`, IBPS RRB PO Mains, Dec 28, 2025, Q2, Q4, Q6, Q19, Q22, Q26, Q37 / Adda247 2025 PDF)**: Excel formula summing ONLY cells A2 and A4 (`=SUM(A2,A4)`); number of default text placeholders on a new blank slide (`2 placeholders`); MS Office app for letters/resumes (`Microsoft Word`); feature NOT under Insert tab in Excel (`Macros`); Excel remainder function (`MOD()`); key activating Menu Bar options in Excel (`Alt`); effect of Strikethrough in Word (`draws a line through the middle of the text`). Source: [IBPS RRB PYQs](https://www.adda247.com/jobs/ibps-rrb-previous-year-question-paper/).
- **PYQ (`2025`, IBPS RRB Clerk Mains, Q1, Q5, Q6, Q7, Q9, Q10, Q14, Q17, Q21, Q27, Q32, Q40 / Adda247 2025 PDF)**: App NOT part of Office 365 (`MS Paint`); Word Italic/Bold/Center/Find-Replace shortcuts (`Ctrl+I`, `Ctrl+B`, `Ctrl+E`, `Ctrl+H`); Excel formula prefix (`=`) & sum (`=SUM()`); Word Translate tab (`Review`); Excel Symbols tab (`Insert`); Word Footer purpose (`consistent bottom-page info`). Source: [IBPS RRB PYQs](https://www.adda247.com/jobs/ibps-rrb-previous-year-question-paper/).
- **PYQ (`2023`, IBPS RRB PO/Clerk, Capsule Q1, Q3, Q4, Q10, Q11, Q18, Q19, Q25, Q41, Q42, Q68)**: First Excel row label (`1`); ascending page sizes (`A5 < A4 < Legal`); Word page break (`Ctrl+Enter`); Excel absolute reference symbol (`$`); multi-line cell feature (`Word Wrap`); next workbook (`Ctrl+F6`); Word Citation tab (`References`) & Footnote tab (`References`); run Excel macros (`Alt+F8`); clear character formatting (`Ctrl+Spacebar`); minimum Word table (`1 Row, 1 Column`). Source: [Adda Computer Capsule 2025](https://www.bankersadda.com/wp-content/uploads/multisite/2025/12/09183310/IBPS-RRB-Computer-Capsule-2025-PO-and-Clerk.pdf).
- **PYQ (`ixamBee Scale-II Computer Booklet`, Q35–Q46)**: Absolute reference (`$A$1`), vertical leftmost search (`VLOOKUP`), Mail Merge purpose, PowerPoint `F5` vs `Shift+F5`, MS Access (`desktop RDBMS`). Source: [ixamBee Scale-II Hub](https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus).
- **Expected (`P1-5.4`, source: https://www.bankersadda.com/wp-content/uploads/multisite/2025/12/09183310/IBPS-RRB-Computer-Capsule-2025-PO-and-Clerk.pdf)**: Identify the maximum zoom in MS Word (`500%`) vs Excel/PowerPoint (`400%`), last column header in Excel (`XFD`), and the shortcut for inserting current date vs current time in Excel (`Ctrl+;` vs `Ctrl+Shift+;`).

> [!summary] Quick revision
> - **Word**: Zoom **`10%–500%`**; min table `1×1`; `Ctrl+H` (Replace), `Ctrl+K` (Hyperlink), `Ctrl+E` (Center), `Ctrl+Enter` (Page Break), `Ctrl+Spacebar` (Clear format), `Review -> Translate`, `References -> Citation/Footnote`, `Mailings -> Mail Merge`.
> - **Excel**: **`1,048,576` rows × `16,384` cols (`XFD`)**; Zoom `10%–400%`; formulas start with `=`; **`=SUM(A2,A4)`** sums non-contiguous cells; `$A$1` = absolute ref; `F2` (edit), `Ctrl+;` (date), `Ctrl+Shift+;` (time), `Alt+=` (AutoSum), `Alt+F8` (Macros, `View` tab); `MOD()` = remainder; `COUNT` = numbers only vs `COUNTA` = non-empty.
> - **PowerPoint**: Zoom `10%–400%`; Landscape default; **2 default text placeholders** on default blank/title slide; `Ctrl+M` (new slide), `Ctrl+D` (duplicate), `F5` (from start), `Shift+F5` (current slide); **Slide Master** under `View` tab.
> - **Access**: Desktop RDBMS (`.accdb`) with **Tables, Queries, Forms, Reports**; **MS Paint** is NOT part of Office 365.
