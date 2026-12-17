---
title: Computer Fundamentals Hardware and Memory
syllabus_refs: [P1-5.1]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources: [https://www.ibps.in/wp-content/uploads/CRP-RRBs-XV-notification_Revised.pdf, https://www.bankersadda.com/wp-content/uploads/multisite/2025/12/09183310/IBPS-RRB-Computer-Capsule-2025-PO-and-Clerk.pdf, https://www.adda247.com/jobs/ibps-rrb-previous-year-question-paper/, https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/, https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus]
priority: high
---

# Computer Fundamentals Hardware and Memory

> [!exam-focus]
> **How this topic is tested**: Fundamentals, Computer Generations, Hardware Ports, Input/Output Peripherals, and Memory Hierarchy contribute roughly **8–10 questions out of 40** in Computer Knowledge (*estimate, derived from 2023–2025 IBPS RRB PO/Clerk Mains PYQs and the Dec 2025 Scale-II analysis*). Each question carries `0.50` marks (`-0.125` negative) inside a tight **15-minute** section (~22.5 seconds per question). Recent 2025 papers repeatedly tested hardware specifics such as **PS/2 port developer (IBM)**, **PC audio port color coding (Lime Green for speakers/headphones)**, **BIOS/Firmware stored in ROM**, **SSD vs HDD moving parts**, and **3D Printing (Additive Manufacturing)**.

## Core explanation

### 1. Pioneers, Computer Generations, and Classification

#### Landmark Computing Milestones

- **Charles Babbage**: Designed the Difference Engine and conceptualized the **Analytical Engine (1837)** — regarded as the **"Father of the Computer"**. **Lady Ada Lovelace** wrote the first algorithm for it.
- **Alan Turing**: Formalized computability (Turing Machine) and code-breaking (Colossus era).
- **John von Neumann**: Proposed the **Stored-Program Architecture** (1945), where both instructions and data reside in the same addressable memory.
- **ENIAC (1943–1945)**: First general-purpose electronic digital computer by **J. Presper Eckert & John Mauchly**, built with ~18,000 vacuum tubes; followed by **EDVAC** and **UNIVAC**.
- **Indian Milestones**: India's first computer (HEC-2M) was installed at ISI **Kolkata** (1955); India's first indigenous supercomputer **PARAM 8000** was developed by **C-DAC, Pune (1991)**.

#### Five Generations of Computers

| Generation | Approx. Era | Core Electronic Component | Key Languages & Software | Representative Systems |
|---|---|---|---|---|
| **1st Gen** | 1940–1956 | **Vacuum Tubes** (magnetic drums) | Machine (`0/1`) & Assembly | ENIAC, EDVAC, UNIVAC-I |
| **2nd Gen** | 1956–1963 | **Transistors** (magnetic core) | High-level (**FORTRAN**, **COBOL**), Batch OS | IBM 1401, IBM 7094, CDC 3600 |
| **3rd Gen** | 1964–1971 | **Integrated Circuits (ICs)** (SSI/MSI) | C, Pascal; **Time-sharing & Real-Time OS** | IBM System/360, PDP-8 |
| **4th Gen** | 1971–Present | **Microprocessors (VLSI)** | C++, Java, GUI OS, DBMS | Intel 4004, Altair 8800, Pentium PCs |
| **5th Gen** | Present & Beyond | **ULSI** (billions of transistors) | Parallel processing, **AI, ML, Robotics** | Quantum/AI accelerators, Supercomputers |

- **Classification by Data & Scale**:
  - *By Signal*: **Analog** (continuous physical measurements, e.g., thermometer/speedometer), **Digital** (discrete binary `0/1`), **Hybrid** (analog sensors + digital processing, e.g., ICU monitors, geological/defense simulators).
  - *By Scale*: **Microcomputer** (desktop, laptop, tablet), **Minicomputer** (mid-range multi-user server), **Mainframe** (enterprise banking/airline bulk processing), **Supercomputer** (weather, nuclear, AI modeling; CDC 6600 first successful supercomputer; speed measured in **FLOPS**).

### 2. Von Neumann Architecture, CPU, Buses, and Hardware Ports

The **Central Processing Unit (CPU)** is the brain of the computer, executing the continuous **Fetch → Decode → Execute** instruction cycle:
1. **Arithmetic Logic Unit (ALU)**: Executes arithmetic (`+`, `-`, `*`, `/`) and logical/comparison (`AND`, `OR`, `<`, `=`) operations.
2. **Control Unit (CU)**: Directs and coordinates the **sequence of operations**, timing signals, and data movement across memory, ALU, and I/O—it **never** performs arithmetic calculations itself.
3. **Registers**: Ultra-fast local CPU storage inside the processor (`Accumulator` holds ALU results; `Program Counter` holds the **next instruction address**; `Instruction Register` holds the current instruction; `MAR` holds target memory address).

- **Motherboard & System Buses**: The **Motherboard** is the main Printed Circuit Board (PCB) housing the CPU socket, RAM slots, ROM/BIOS chip, chipset, and expansion slots (`ATX` = Advanced Technology eXtended). **SMPS** (Switched-Mode Power Supply) converts AC mains to regulated DC rails. Components communicate across three buses:
  - **Address Bus** (**Unidirectional**, CPU → Memory/I/O): Carries target memory addresses.
  - **Data Bus** (**Bidirectional**): Transfers actual instructions and data.
  - **Control Bus** (**Bidirectional**): Carries read/write/clock/interrupt signals.

#### Hardware Connectors, Ports, and Color Coding (High-Yield 2025 PYQs)

| Port / Connector | Developer / Standard | Primary Purpose & Exam Fact |
|---|---|---|
| **PS/2 Port** | **IBM (1987)** (Personal System/2) | 6-pin mini-DIN for keyboard (**Purple**) and mouse (**Green**); largely replaced by USB |
| **Audio Jacks (PC 99)** | Microsoft / Intel PC 99 Spec | **Lime Green** = **Speakers / Headphones (Line-Out)**; **Pink** = Microphone In; **Blue** = Line-In; Black = Rear Surround; Orange = Center/Subwoofer |
| **USB** | USB-IF (Universal Serial Bus) | Hot-pluggable universal port for flash drives, external HDDs, keyboards, printers (USB-A, USB-C) |
| **HDMI vs VGA** | Display interfaces | **HDMI** carries uncompressed **digital video + audio**; **VGA** (15-pin blue) carries **analog video only** |
| **RJ-45 vs RJ-11** | Network / Telecom | **RJ-45** (8-pin) = Ethernet LAN cable; **RJ-11** (4/6-pin) = Telephone / DSL line |
| **SATA vs BNC** | Storage / RF Coax | **SATA** connects internal HDD/SSD to motherboard; **BNC** connects coaxial RF cables |

### 3. Input, Output, and Dual-Mode Peripherals

- **Keyboard Key Groups**: **Alphanumeric** (`A–Z`, `0–9`), **Function Keys** (`F1–F12`), **Toggle Keys** (`Caps Lock`, `Num Lock`, `Scroll Lock` — flip state on each press), **Modifier Keys** (`Shift`, `Ctrl`, `Alt`, `Fn` — modify another key, do nothing alone), **Navigation Keys** (Arrows, `Home`, `End`, `PgUp`, `PgDn`), **Special Keys** (`Esc` cancels/aborts operation; `Tab` moves to next tab stop/field; `Backspace` deletes 1 char to **left** of cursor; `Delete` deletes 1 char to **right**).
- **Pointing & Recognition Input**: Mouse (invented by **Douglas Engelbart**), Trackball, Joystick, Touchpad, Light Pen, **Graphic Tablet / Stylus** (captures handwritten signatures), Scanner (hard copy → digital soft copy).
  - **MICR** (Magnetic Ink Character Recognition): Reads iron-oxide magnetic characters at the bottom of **bank cheques** (high security).
  - **OCR** (Optical Character Recognition): Scans printed/typed pages and converts them into **editable digital text**.
  - **OMR** (Optical Mark Recognition): Detects dark pen/pencil bubbles on exam answer sheets via reflected light.
  - **BCR** (Barcode Reader): Reads parallel vertical lines of varying widths (vs 2D **QR Code**).
- **Dual Input/Output Devices**: **Touchscreen** (touch input + visual display), **Modem** (modulates/demodulates signals), **NIC** (Network Interface Card), **Headset** (mic + earpieces), **Multifunction Printer (MFP)**, **Fax**.
- **Output Devices**:
  - **Monitors**: CRT (bulky cathode ray), LCD (Liquid Crystal Display), LED, OLED, TFT (Thin-Film Transistor). Sharpness measured by **Resolution** (pixels); **Soft Copy** = screen output vs **Hard Copy** = printed output.
  - **Impact Printers** (strike inked ribbon onto paper; noisy, **can print carbon copies**): **Dot Matrix** (9–24 pins), **Daisy Wheel** (slow, 25–55 cps), **Line / Drum / Chain / Band** printers.
  - **Non-Impact Printers** (no physical ribbon contact; quiet, faster): **Inkjet** (sprays charged ink droplets), **Laser** (uses **toner cartridge, drum unit, fuser**, and page buffer—fastest office printer), **Thermal** (heats coated thermochromic paper for ATM/POS receipts), **3D Printer** (**Additive Manufacturing**—builds 3D physical objects layer by layer from digital models). Speed measured in **PPM** (Pages Per Minute); print resolution in **DPI** (Dots Per Inch).
  - **Plotter**: Draws continuous high-precision vector lines using automated pens (CAD, blueprints, maps).

### 4. Memory Hierarchy, Primary vs Secondary Storage, and Booting

```mermaid
flowchart TD
  REG["1. CPU Registers (Fastest, Flip-Flops, KB)"] --> L1["2. Cache Memory L1/L2/L3 (SRAM, MB)"]
  L1 --> RAM["3. Main Memory RAM (DRAM, Volatile, GB)"]
  RAM --> ROM["4. ROM / Firmware (BIOS/UEFI, Non-Volatile)"]
  ROM --> SSD["5. SSD / Flash (NAND, No Moving Parts, TB)"]
  SSD --> HDD["6. HDD / Optical / Tape (Mechanical, Slowest, Cheapest/bit)"]
```

The memory hierarchy diagram orders computer storage from the CPU core outward. As you move downward from CPU Registers and SRAM Cache through DRAM, Firmware ROM, and Flash SSDs to mechanical Hard Disks and Magnetic Tape, **access time slows and cost per bit falls while capacity expands dramatically**.

#### Primary vs Secondary Memory Details

- **RAM (Random Access Memory — Volatile, Read/Write)**: Holds active OS, running applications, clipboard contents, and working documents; erased on power loss.
  - **SRAM (Static RAM)**: Built from flip-flops; **does NOT require periodic refreshing**; faster and costlier; used for **CPU Cache**.
  - **DRAM (Dynamic RAM)**: Built from 1 transistor + 1 capacitor; **must be continually refreshed**; used for **Main System RAM** (`DDR4` / `DDR5`).
- **ROM (Read-Only Memory — Non-Volatile)**: Retains firmware without power.
  - **Masked ROM** (programmed at factory) → **PROM** (written once with a PROM burner) → **EPROM** (erased via **Ultraviolet light**) → **EEPROM** (erased via **electrical charge**; basis of modern **Flash Memory** in SSDs/USB drives).
- **Virtual Memory**: Uses a portion of secondary storage (HDD/SSD pagefile/swap) as an extension of RAM when physical RAM fills up.
- **Secondary Storage**:
  - **HDD (Magnetic)**: Rotating platters coated with magnetic material spinning around a spindle (speed in **RPM**), organized into concentric **Tracks**, subdivided into **Sectors** (created during Disk Formatting).
  - **SSD (Solid-State Drive)**: Uses NAND Flash chips with **zero mechanical moving parts** (shock-resistant, silent, vastly faster than HDD).
  - **Optical Discs (Laser read/write)**: **CD-ROM** (~700 MB), **DVD** (4.7 GB single-layer / 8.5 GB dual-layer), **Blu-ray Disc (BD)** (25 GB single-layer, blue-violet laser).
- **Booting, Firmware, POST, and CMOS**:
  - **Firmware**: Low-level software permanently embedded in hardware (**ROM / Flash ROM chip on motherboard**), such as **BIOS** (Basic Input/Output System) or modern **UEFI**.
  - **Cold Boot** (powering on from a completely off state) vs **Warm Boot** (restarting an already powered computer via `Restart` or `Ctrl+Alt+Del`).
  - **POST (Power-On Self-Test)**: Diagnostic check run by BIOS/UEFI immediately at power-on to verify RAM, CPU, keyboard, and drives before loading the **Bootloader** from MBR/GPT disk into RAM.
  - **CMOS Battery**: Small coin-cell battery preserving BIOS settings and the Real-Time Clock (RTC) while unplugged.

## Mnemonics

- **PC 99 Audio Jack Colors ("Pink Mic, Green Sound, Blue Line")**: **Pink** = Mic In, **Lime Green** = Speakers/Headphones Out, **Light Blue** = Line In.
- **5 Generations ("Very Tiny Integrated Microprocessors Understand AI")**: 1 **V**acuum Tubes → 2 **T**ransistors → 3 **I**Cs → 4 **M**icroprocessors (VLSI) → 5 **U**LSI / **AI**.
- **ROM Erasure ("UV-E vs Electro-EE")**: **EPROM** = erased by **UV** light; **EEPROM** = erased by **E**lectrical charge.
- **Speed Chain ("Real Champions Run Fast Inside Storage")**: **R**egisters > **C**ache (SRAM) > **R**AM (DRAM) > **F**lash/SSD > **H**DD/Optical.

## Related notes

- [[Computer Organization and Compiler Design]]
- [[Number Systems Logic and Abbreviations]]
- [[Operating Systems Extensions and Shortcuts]]
- [[Networking Internet Ports and Cyber Hygiene]]
- [[DBMS and SQL Fundamentals]]
- [[Data Communication and Computer Networks]]
- [[MS Office Suite Word Excel PowerPoint]]
- [[Operating Systems and Linux]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (`2025`, IBPS RRB PO Mains, Dec 28, 2025, Q1, Q5, Q7, Q8, Q10, Q13 / Adda247 2025 PDF)**: Who developed the PS/2 port (`IBM`); which audio port color connects speakers/headphones (`Lime Green`); where is BIOS stored and loaded from (`ROM chip on motherboard`); what do SSDs lack compared to HDDs (`Mechanical moving parts`); which manufacturing process underpins 3D printing (`Additive manufacturing`); what is the primary function of the CPU (`Fetching, decoding, and executing instructions`)? Source: [IBPS RRB PYQs](https://www.adda247.com/jobs/ibps-rrb-previous-year-question-paper/).
- **PYQ (`2025`, IBPS RRB Clerk Mains, Q8, Q12, Q18, Q29, Q35, Q36 / Adda247 2025 PDF)**: Key deleting character left of cursor (`Backspace`); memory category of EEPROM (`Non-volatile memory`); common peripheral interface (`USB`); volatile memory example (`RAM`); parallel-line machine code (`Barcode`); print resolution unit (`DPI`). Source: [IBPS RRB PYQs](https://www.adda247.com/jobs/ibps-rrb-previous-year-question-paper/).
- **PYQ (`2024`, IBPS RRB PO/Clerk, Q11, Q36, Q43, Q59 / Adda Computer Capsule 2025)**: Concentric circles on a hard disk (`Tracks`); printer printing multiple copies using carbon paper (`Dot Matrix`); circuit holding a single bit (`Flip-Flop`); full form of ATX (`Advanced Technology eXtended`). Source: [Adda Computer Capsule 2025](https://www.bankersadda.com/wp-content/uploads/multisite/2025/12/09183310/IBPS-RRB-Computer-Capsule-2025-PO-and-Clerk.pdf).
- **Expected (`P1-5.1`, source: https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus)**: Distinguish SRAM (cache, no refresh needed) from DRAM (main memory, continuous refresh), and identify which bus is strictly unidirectional (`Address Bus`).

> [!summary] Quick revision
> - **5 Generations**: 1 Vacuum Tubes → 2 Transistors → 3 ICs → 4 Microprocessors (VLSI) → 5 ULSI/AI.
> - **Hardware Ports**: **PS/2 = IBM (1987)**; **Audio Line-Out = Lime Green** (Pink = Mic, Blue = Line-In); **RJ-45** = Ethernet; **SATA** = internal drive.
> - **CPU**: **ALU** (compute), **CU** (control sequence), **Registers** (fastest memory); **Address Bus** is unidirectional, **Data/Control Buses** are bidirectional.
> - **I/O Devices**: **Touchscreen & Modem** = Dual I/O; **MICR** = bank cheques; **OCR** = editable text; **OMR** = exam sheets; **Dot Matrix** = impact + carbon copies; **Laser** = non-impact toner/drum/fuser; **3D Printer** = Additive manufacturing.
> - **Memory Speed**: **Registers > L1/L2/L3 Cache (SRAM) > Main RAM (DRAM) > ROM > SSD (no moving parts) > HDD > Optical (CD 700 MB / DVD 4.7 GB / Blu-ray 25 GB)**.
> - **Booting**: **BIOS/UEFI Firmware** lives in non-volatile **ROM**; runs **POST** during **Cold/Warm Boot**; **EPROM** = UV erase, **EEPROM** = electrical erase.
