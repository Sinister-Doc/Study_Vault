---
title: SDA Computer Knowledge Quick Guide
syllabus_refs: [P2-3.1]
syllabus_refs_partial: []
last_verified: 2026-12-30
sources: [https://cetonline.karnataka.gov.in/keawebentry456/gpcfdasdarpc2026/rpc_SDAkannada.pdf, https://support.microsoft.com/office/keyboard-shortcuts-in-word-95ef8ff9-726c-4eff-9fc9-9cb5fc2f65ae, https://support.microsoft.com/office/keyboard-shortcuts-in-excel-1798d9d5-842a-42b8-9399-9b676d267098, https://support.microsoft.com/windows/use-voice-typing-to-talk-instead-of-type-on-your-pc-f4955b9a-aeb4-4df8-9271-bfef608c0280, https://www.digitalindia.gov.in, https://digilocker.gov.in, https://indiaai.gov.in, https://www.meity.gov.in, https://www.pib.gov.in, https://learnwithanil.in/karnataka-fda-sda/papers/kea-sda-october-2026-kannada-english-computer-question-paper-with-answers.html]
priority: high
---

# SDA Computer Knowledge Quick Guide (`ಕಂಪ್ಯೂಟರ್ ಜ್ಞಾನ`)

> [!exam-focus]
> **Weightage & Pattern (estimate, derived from 9 KEA Paper-2 exams, n = 896, years 2023–2026):** Computer Knowledge carries **30 of 100 marks** in Paper 2 (30.0% observed share; bilingual EN/KN). Subtopic mix: **Internet, Networking & Security (83 Qs)** > **Computer Fundamentals (79 Qs)** > **MS Office & Applications (65 Qs)** > **OS & Software (42 Qs)**.
> **2026 Trap Alert:** Expect **Match-the-Following** (generations, DBMS keys, cyber attacks, cloud apps), **True/False & Multi-statement combos** (RAM volatility, Firewall scope, Supercomputer uses), and **Negative Framing** (`NOT an OS`, `NOT optical`, `NOT binary`, `NOT an ERP`).

---

## 1. Generations & Types of Computers

| Gen | Period | Core Technology | Key Feature & Examples |
|---|---|---|---|
| **1st** | 1940s–1956 | **Vacuum Tubes** | Huge, high heat, machine language, punch cards (*ENIAC, UNIVAC I*) |
| **2nd** | 1956–1963 | **Transistors** | Smaller, faster; assembly + FORTRAN/COBOL (*IBM 1401, IBM 7090*) |
| **3rd** | 1964–1971 | **Integrated Circuits (IC)** | Silicon chip; OS, keyboard & monitor (*IBM System/360, PDP-8*) |
| **4th** | 1971–Present | **Microprocessors (VLSI)** | Very Large Scale Integration; PC revolution (*Intel 4004, IBM PC, Apple II*) |
| **5th** | Present & Beyond | **ULSI & AI** | Ultra Large Scale Integration, parallel processing, ML/NLP (*supercomputers, AI*) |

- **Speed Order (Fastest → Slowest, Oct 2026 Q93!):** **Supercomputer > Mainframe > Minicomputer > Microcomputer**.
- **Supercomputer Trap (Oct 2026 Q82!):** Used for **space, weather, earthquake modelling, nuclear simulation** — NOT primarily as bulk data-storage warehouses!

---

## 2. CPU, Architecture & Memory Hierarchy

- **CPU (`Central Processing Unit`) = Brain of the computer:**
  - **ALU** (Arithmetic Logic Unit): math & logic (`+, -, >, =`).
  - **CU** (Control Unit): directs data/instruction flow.
  - **Registers:** tiny, ultra-fast scratchpads inside CPU.
- **CMOS** (Oct 2026 Q88!): **Complementary Metal-Oxide Semiconductor** — battery-powered chip storing BIOS settings & system clock.
- **Number System Trap:** **Binary** uses **ONLY `0` and `1`** (Base 2). Anything with `2–9` or `A–F` is NOT binary (Oct 2026 Q96: `11A010B110` is Hex/invalid binary!).

```mermaid
flowchart TD
  R["Registers (Fastest, Smallest, Costliest)"] --> L["Cache Memory (SRAM: L1, L2, L3)"]
  L --> M["Main Memory (RAM - Volatile, GB)"]
  M --> RM["ROM / Firmware (Non-Volatile BIOS/UEFI)"]
  RM --> SS["Secondary Storage (SSD / HDD - TB)"]
  SS --> AR["Archive / Optical / Tape (Slowest, Cheapest)"]
```

This pyramid stacks computer memory from fastest and smallest at the top (CPU registers) to slowest and cheapest at the bottom (secondary and archival storage). As you move **up**, speed and cost per byte rise while capacity shrinks; as you move **down**, capacity grows and data becomes non-volatile.

### RAM vs ROM

| Feature | RAM (Random Access Memory) | ROM (Read-Only Memory) |
|---|---|---|
| **Volatility** | **Volatile** (clears when power cuts) | **Non-volatile** (permanent) |
| **Role** | Holds active data/instructions before CPU execution | Stores startup firmware (**BIOS / UEFI** boot code) |
| **Subtypes** | **SRAM** (fast, cache, flip-flops) · **DRAM** (main RAM, needs refresh) | **PROM** · **EPROM** (UV erase) · **EEPROM** (electrical erase) |
| **Trap (Oct 2026 Q92)** | Holds live execution code & uses flip-flops/transistors | Does **NOT** act as working RAM; **ROM**, not RAM, stores bootable firmware! |

### Storage Units (`× 1024 = 2¹⁰` Binary Scale)

| Unit | Equal To | Unit | Equal To |
|---|---|---|---|
| **1 Bit** | Single `0` or `1` | **1 MB** | 1,024 KB |
| **1 Nibble** | **4 Bits** | **1 GB** | 1,024 MB |
| **1 Byte (B)** | **8 Bits** | **1 TB** | 1,024 GB |
| **1 KB** | 1,024 Bytes | **1 PB** | 1,024 TB |

*(Above PB: Exabyte `EB` → Zettabyte `ZB` → Yottabyte `YB`.)*

---

## 3. Input / Output & Software Basics

- **Input:** Keyboard, Mouse, Joystick, Microphone, **Digitizer / Graphics Tablet** (converts pictures, maps & drawings into digital form — Oct 2026 Q71!), **Scanner**, **OMR**, **OCR**, **Barcode Reader**, **MICR** (bank cheques — magnetic ink!).
- **Output:** Monitor, Printer (Impact: Dot Matrix; Non-impact: Inkjet, Laser), Plotter (large engineering blueprints), Speaker, Projector.
- **Software Split:** **System Software** (OS, Drivers, Utilities) vs **Application Software** (MS Office, billing/inventory ERP — Oct 2026 Q80!). *Not an ERP:* **Firefox** (browser! Oct 2026 Q83). *Not a game engine:* **AutoCAD** (CAD drafting! Oct 2026 Q90).
- **Dev Terms Trap (Oct 2026 Q73!):** **Testing** = *finding* bugs/errors; **Debugging** = *fixing* bugs; **Compiling** = whole code → machine code; **Interpreting** = line-by-line translation.

---

## 4. Operating Systems & Booting Process

- **Common OS:** Windows, Linux, macOS, Android, iOS. *(Trap Oct 2026 Q89: **`ViOS`** is NOT an OS!)*
- **Cold Boot (Hard):** Starting from **power OFF**. **Warm Boot (Soft):** **Restarting** while already powered ON (skips some hardware checks).
- **5-Step Booting Sequence:**
  1. **Power-On → BIOS/UEFI:** CPU executes motherboard firmware (**BIOS** = legacy 16-bit MBR; **UEFI** = modern 32/64-bit GPT + Secure Boot).
  2. **POST (Power-On Self-Test):** Checks RAM, keyboard, drives (beeps on failure).
  3. **Boot Device & Bootloader:** Reads boot sector to launch Windows Boot Manager / GRUB.
  4. **Load Kernel into RAM:** Copies OS core from SSD/HDD into fast RAM.
  5. **Init & GUI:** Loads drivers, file systems, services, and login desktop.

---

## 5. MS Office Essentials & Top 30 Shortcuts

- **Extensions:** Word **`.docx`** · Excel **`.xlsx`** · PowerPoint **`.pptx`**.
- **Word:** **Mail Merge** creates personalized bulk letters/labels from main doc + data source (Oct 2026 Q78!).
- **Excel:** Formulas **always begin with `=`** (Oct 2026 Q99!). Dropdown list = **Data Validation** (Oct 2026 Q79!). Best tool for sales trend visuals = **Spreadsheet with chart** (Oct 2026 Q100!).
- **PowerPoint:** **Template** = reusable blueprint/pattern of slides (Oct 2026 Q81!); **Theme** = colors/fonts/effects style.

### Top 30 Must-Know Keyboard Shortcuts

| # | Key | Action | # | Key | Action |
|---|---|---|---|---|---|
| 1 | **`Ctrl + C`** | Copy | 16 | **`Win + V`** | Clipboard history |
| 2 | **`Ctrl + X`** | Cut | 17 | **`Win + L`** | Lock PC |
| 3 | **`Ctrl + V`** | Paste | 18 | **`F1`** | Open Help *(Oct 2026 Q87!)* |
| 4 | **`Ctrl + Z`** | Undo | 19 | **`F2`** | Rename / Edit Excel cell |
| 5 | **`Ctrl + Y`** | Redo | 20 | **`F4`** | Repeat / Toggle `$` ref in Excel |
| 6 | **`Ctrl + A`** | Select All | 21 | **`Ctrl + B / I / U`** | Bold / Italic / Underline |
| 7 | **`Ctrl + S`** | Save | 22 | **`Ctrl + E`** | Center align (Word) |
| 8 | **`Ctrl + P`** | Print | 23 | **`Ctrl + J`** | Justify align (Word) |
| 9 | **`Ctrl + F`** | Find | 24 | **`Ctrl + Enter`** | Page break (Word) |
| 10 | **`Ctrl + H`** | Find & Replace | 25 | **`Shift + F3`** | Change text case (Word) |
| 11 | **`Alt + Tab`** | Switch open apps | 26 | **`Alt + =`** | AutoSum (Excel) |
| 12 | **`Win + H`** | Voice Typing *(Oct 2026 Q86!)* | 27 | **`Ctrl + ;`** | Insert today's date (Excel) |
| 13 | **`Win + E`** | Open File Explorer | 28 | **`Ctrl + Shift + ;`** | Insert current time (Excel) |
| 14 | **`Win + D`** | Show / Hide Desktop | 29 | **`F5` / `Shift + F5`** | PPT slideshow: start / current slide |
| 15 | **`Alt + F4`** | Close active window | 30 | **`Ctrl + M` / `Ctrl + D`** | PPT: new slide / duplicate |

---

## 6. DBMS Basics (`ಡೇಟಾಬೇಸ್`)

- Supports **multi-user** access, **data integrity**, and **consistency** (Oct 2026 Q94!). Used in banking, e-commerce, railways.
- **Relational Terms (asked Oct 2026 Q77 & Q97!):**

| RDBMS Term | Common Name | Meaning |
|---|---|---|
| **Relation** | **Table** | Organized rows & columns |
| **Tuple / Record** | **Row** | One complete entry |
| **Attribute / Field** | **Column** | Property (Name, Roll No) |
| **Domain** | **Permissible values** | Allowed data set for a column |
| **Primary Key** | Unique ID | Uniquely identifies each row (no NULL/duplicates) |
| **Foreign Key** | Link key | Connects **two tables** via another table's Primary Key |
| **Query (SQL)** | Command | Retrieves, inserts, updates, or deletes data |

---

## 7. Networks, OSI 7-Layer Stack & Protocols

```mermaid
flowchart TD
  L7["L7 Application (HTTP, HTTPS, FTP, SMTP, DNS)"] --> L6["L6 Presentation (Encrypt, Compress, Format)"]
  L6 --> L5["L5 Session (Start/Manage Dialogs)"]
  L5 --> L4["L4 Transport (TCP/UDP, Ports - Segments)"]
  L4 --> L3["L3 Network (IP, Routing - Packets)"]
  L3 --> L2["L2 Data Link (MAC, Switch - Frames)"]
  L2 --> L1["L1 Physical (Cables, Hub, Bits)"]
```

This diagram displays the OSI model from Layer 7 (closest to the user) down to Layer 1 (physical wires and signals). Remember each layer's **data unit** (**Bits → Frames → Packets → Segments**) and hardware (**Hub = L1, Switch = L2, Router = L3**), because KEA loves mixing Layer 2 MAC addresses with Layer 3 IP addresses!

### Protocols, Ports & Web Basics

| Protocol | Port | Transport | Job |
|---|---|---|---|
| **HTTP** | **80** | TCP | Unencrypted web browsing |
| **HTTPS** | **443** | TCP | **Secure/encrypted** web & banking (SSL/TLS — Oct 2026 Q98!) |
| **FTP** | **20 / 21** | TCP | File transfer (20 data, 21 control) |
| **SMTP** | **25** *(587)* | TCP | **Send** outgoing emails |
| **POP3** | **110** *(995)* | TCP | Download email (usually removes server copy) |
| **IMAP** | **143** *(993)* | TCP | Sync email (keeps server copy) |
| **DNS** | **53** | UDP / TCP | Converts domain name → IP address |
| **SSH** | **22** | TCP | **Encrypted** remote login |
| **Telnet** | **23** | TCP | **Unencrypted** remote login |

- **IPv4 vs IPv6:** **IPv4** = **32-bit**, dotted decimal (`192.168.1.1`), ~4.3 billion addresses. **IPv6** = **128-bit**, colon-separated hexadecimal, built to stop IPv4 exhaustion.
- **Web Terms (Oct 2026 Q72!):** **Browser** = software (Chrome, Firefox); **URL** = web address; **HTTPS** = protocol; **Cookies** = small text file saved by websites.
- **Email Fields:** **`To`** = primary recipient · **`CC`** (Carbon Copy) = visible to everyone · **`BCC`** (Blind Carbon Copy) = **hidden** from other recipients.

---

## 8. Cybersecurity, Cloud, AI & Digital India

### Malware & Threats (Oct 2026 Q75!)
- **Virus:** malicious code attached to a host file (needs human action). **Worm:** self-replicates across networks. **Trojan:** disguised as a useful app. **Ransomware:** locks files for ransom. **Spyware:** silently steals activity.
- **Social Engineering:** manipulating human behaviour · **Phishing:** deceptive fake links/emails to steal credentials · **DDoS:** flooding a server/network to overload it.

### Firewall vs IDS vs IPS

| Tool | Role | Action / Position |
|---|---|---|
| **Firewall** | Filters access by IP/port/rules | **Active** perimeter guard (blocks **both external & internal** policy traffic — NOT *internal only*, Oct 2026 Q76!) |
| **IDS** (Intrusion Detection) | **Detects & alerts** on threats | **Passive** — out-of-band (reads a copy of traffic) |
| **IPS** (Intrusion Prevention) | **Detects & blocks** live | **Active** — **inline** directly in traffic path |

- **India Cyber Laws:** **IT Act, 2000** (major **2008** amendment: cyber terror, privacy, removed ₹1 cr cap in Sec 43; **Jan Vishwas Act, 2023** formally omitted Sec 66A) · **CERT-In** (nodal cyber incident agency under **MeitY**) · **DPDP Act, 2023** (Digital Personal Data Protection Act, Presidential assent **11 Aug 2023**).

### Cloud Tools, Digital India & IndiaAI
- **Cloud Models:** **IaaS** (servers/infra) · **PaaS** (dev platform) · **SaaS** (ready apps: Gmail, Google Workspace).
- **Productivity Match (Oct 2026 Q84!):** **Trello** = project tasks · **Google Workspace** = cloud suite (email/storage) · **Zoom** = video meetings · **AnyDesk** = remote desktop.
- **Digital India:** Launched **1 July 2015** under **MeitY**; **9 core pillars** (Broadband Highways, Universal Mobile, Public Internet/CSCs, e-Governance, e-Kranti, Info for All, Electronics Mfg, IT for Jobs, Early Harvest).
- **Flagship DPI:** **DigiLocker** (cloud paperless docs — **78 crore+ (780M+) registered users** by late 2026, PIB; *53.92 cr in mid-2025*; Oct 2026 Q85!), **UMANG** (single app for central/state services), **UPI / BHIM** (NPCI real-time payments).
- **IndiaAI Mission:** Approved **7 March 2024** (**₹10,371.92 crore**, 5 yrs); **7 pillars** under MeitY — initial **10,000+ GPU** target surpassed with **38,000+ GPUs** onboarded by 2026 (PIB), **AIKosh** dataset platform, sovereign foundational models, **IndiaAI FutureSkills**, and Safe & Trusted AI governance.

## Mnemonics
- **OSI Layers (Bottom → Top, L1 → L7):** **P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way (*Physical, Data Link, Network, Transport, Session, Presentation, Application*).
- **Computer Generations:** **V**ery **T**iny **I**ntegrated **M**icro **A**I (*Vacuum Tube → Transistor → IC → Microprocessor/VLSI → AI/ULSI*).
- **Memory Units Upward:** **B**ig **N**ice **B**ox **K**eeps **M**any **G**iant **T**iny **P**ackages (*Bit, Nibble, Byte, KB, MB, GB, TB, PB*).
- **Email `SMTP` vs `POP/IMAP`:** **`S`MTP = `S`end** · **`P`OP/`I`MAP = `P`ick up / `I`nbox sync**.
- **IDS vs IPS:** **I`D`S = `D`etects (alarm)** · **I`P`S = `P`revents (locks door)**.

## Related notes
- [[SDA_General_Kannada_Quick_Guide]]
- [[SDA_General_English_Quick_Guide]]
- [[SDA_State_and_Regional_Administration]]
- [[SDA_Current_Affairs_2026_Quick_Pack]]

## Likely questions and PYQs
- **PYQ (KEA SDA Oct 2026 P2, Q74):** Match 1st–5th Computer Generations (`Vacuum tubes, Transistors, IC, VLSI, ULSI`) — Key: **`a-iii, b-v, c-i, d-ii, e-iv`**.
- **PYQ (KEA SDA Oct 2026 P2, Q76):** True/False — *(a) Firewall deals with internal threats only. (b) Antivirus deals with both internal & external.* — Key: **`(a) False, (b) True`**.
- **PYQ (KEA SDA Oct 2026 P2, Q85):** MeitY cloud software for paperless governance — Key: **`DigiLocker`**.
- **PYQ (KEA SDA Oct 2026 P2, Q86 & Q87):** Windows Voice Typing shortcut (**`Win + H`**) & Help key (**`F1`**).
- **PYQ (KEA SDA Oct 2026 P2, Q92):** RAM statements — Key: **`(b) holds data before CPU execution` & `(c) made of flip-flops/transistors`** (NOT permanent; NOT bootable storage!).
- **PYQ (KEA SDA Oct 2026 P2, Q97):** Match RDBMS terms (`Tuple=Row, Attribute=Column, Relation=Table, Domain=Permissible values`).
- **Expected (derived from MeitY + KEA 2026 pattern):** Match *SMTP (25), HTTPS (443), DNS (53), SSH (22)* or *Digital India (2015), IT Act (2000/2008), DPDP Act (2023)*.

> [!summary] Quick revision
> - **Generations:** Vacuum → Transistor → IC → **VLSI** Microprocessor → **ULSI** AI.
> - **Units:** 1 Nibble = **4 bits** · 1 Byte = **8 bits** · every step above = **× 1,024**.
> - **RAM = volatile** active workspace; **ROM = non-volatile** BIOS/UEFI firmware.
> - **Boot order:** Power → BIOS/UEFI → **POST** → Bootloader → **Kernel → RAM** → GUI.
> - **OSI 7:** *PDNTSPA*; **IPv4 = 32-bit**, **IPv6 = 128-bit**; **HTTPS = 443**, **HTTP = 80**, **DNS = 53**, **SMTP = 25**.
> - **Office:** Excel formula = **`=`**, Dropdown = **Data Validation**, Voice typing = **`Win + H`**, Help = **`F1`**.
> - **Digital India:** **1 July 2015** (9 pillars) · **DigiLocker, UMANG, UPI/BHIM** · **DPDP Act 2023**.
