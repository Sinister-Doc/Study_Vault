---
title: Computer Knowledge — Complete Primer (FDA Paper 2)
aliases:
  - ಕಂಪ್ಯೂಟರ್ ಜ್ಞಾನ
  - Computer Knowledge Paper 2
syllabus_refs: [P2-3.1]
syllabus_refs_partial: []
last_verified: 2026-12-30
sources:
  - https://en.wikipedia.org/wiki/OSI_Model
  - https://en.wikipedia.org/wiki/IPv6
  - https://support.microsoft.com/en-us/accessibility/excel/keyboard-shortcuts-in-excel
  - https://support.microsoft.com/office/keyboard-shortcuts-in-word-95ef8ff9-726c-4eff-9fc9-9cb5fc2f65ae
  - https://www.meity.gov.in
  - https://www.pib.gov.in
  - https://indiaai.gov.in
  - https://csrc.nist.gov/pubs/sp/800/145/final
  - https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-145.pdf
  - https://learnwithanil.in/karnataka-fda-sda/papers/kea-fda-2026-kannada-english-computer-question-paper-with-answers.html
  - https://learnwithanil.in/karnataka-fda-sda/papers/kea-fda-kalyana-karnataka-december-2025-kannada-english-computer-question-paper-with-answers.html
priority: high
---

# Computer Knowledge — Complete Primer

**Paper 2 Weightage:** **30 / 100 marks** (fixed **35 Kannada : 35 English : 30 Computer** split — bilingual Kannada + English!). Highest ROI technical block: Networking/Security + Fundamentals + MS Office drive **over 80%** of all Computer PYQs.

> [!exam-focus] KEA FDA Computer Traps (Verified from Dec 2025 & Jan 2026 Papers)
> 1. **RAM vs ROM statement trap (Jan 2026 Q93):** RAM is **volatile** & directly accessed by CPU; ROM is **non-volatile** (firmware stores boot code; KEA key marks *"cannot be directly accessed"* as true in user-processing context — contrast carefully!).
> 2. **Proxy vs VPN trap (Jan 2026 Q77):** A proxy hides your IP & boosts speed via caching — it does **NOT** provide full network security and is **NOT** identical to a VPN!
> 3. **Incognito Mode trap (Jan 2026 Q98):** Does **NOT** save browsing history & allows multiple logins — does **NOT** hide IP address or block viruses!
> 4. **BIOS vs UEFI (Jan 2026 Q89):** BIOS = slower boot, legacy limits; UEFI = faster boot, modern hardware/GPT support.
> 5. **IT Act 2000 Section 66 (Jan 2026 Q75):** Section **66** = Hacking / dishonest computer offences (civil twin = **Section 43**; Cyber Terrorism = **66F**!).

---

## 1. Five Generations of Computers

| Gen | Era | Core Hardware | Memory / Tech | Examples |
| :-: | --- | --- | --- | --- |
| **1st** | 1940s–1956 | **Vacuum Tubes** | Magnetic drum / tape, punched cards, machine lang | ENIAC, UNIVAC I *(India: TIFRAC)* |
| **2nd** | 1956–1963 | **Transistors** | **Magnetic core** memory, COBOL / FORTRAN | IBM 1401, IBM 7090 |
| **3rd** | 1964–1971 | **Integrated Circuits (IC)** | Semiconductor, keyboards/monitors, OS | IBM System/360, PDP-8 |
| **4th** | 1971–Present | **Microprocessors (VLSI)** | Silicon RAM, GUI, PC revolution | Intel 4004, IBM PC |
| **5th** | Present & Beyond | **AI & Parallel Processing (ULSI)** | Neural nets, LLMs, quantum/supercomputing | Supercomputers, AI systems |

*(KEA Jan 2026 Q81 mapped: I→Magnetic drum/tape · II→Magnetic core · III→Semiconductor · IV→Silicon RAM!)*
- **`FLOPS`** *(Jan 2026 Q91)* = **Floating Point Operations Per Second** (supercomputer speed). **`TIFRAC`** *(Dec 2025 Q97)* = *Tata Institute of Fundamental Research Automatic Calculator*.

---

## 2. CPU Architecture & Instruction Cycle

- **ALU (Arithmetic Logic Unit):** Performs math (`+ − × ÷`) & logic (`AND, OR, NOT, XOR`).
- **CU (Control Unit):** Directs timing, control signals, fetches & decodes instructions.
- **Registers:** Ultra-fast tiny CPU storage (*Program Counter, Accumulator, Instruction Register*).
- **Exact CPU Cycle *(Jan 2026 Q92)*:** **`Fetch → Decode → Execute → Store`**.
- **Logic Gates *(Dec 2025 Q82 / Jan 2026 Q97)*:** `AND` = multiplication · `OR` = addition · `NOT` = inverter · `NAND/NOR` = universal gates · `XOR` = true when inputs differ.

---

## 3. Memory Hierarchy & RAM vs ROM

```mermaid
flowchart TD
    M1["1. CPU Registers (Fastest, Smallest, Costliest)"] --> M2["2. Cache Memory (L1 / L2 / L3 - SRAM)"]
    M2 --> M3["3. Primary Memory: RAM (Volatile - DRAM)"]
    M3 --> M4["4. Secondary Storage: SSD and HDD (Non-Volatile)"]
    M4 --> M5["5. Tertiary / Archival: Optical (CD/DVD) and Magnetic Tape"]
```

This pyramid orders computer memory from fastest and smallest at the top (registers inside the CPU) down to slowest, cheapest, and largest at the bottom (magnetic tape). As you move downward, access latency increases sharply while cost per gigabyte drops. Active programs always move from secondary storage into RAM, then Cache, before the CPU processes them.

| Memory Type | Full Form / Tech | Volatile? | Key Fact |
| --- | --- | :---: | --- |
| **SRAM** | Static RAM (flip-flops) | Yes | Faster, costlier, **no refresh needed** — used in **Cache** |
| **DRAM** | Dynamic RAM (capacitors) | Yes | Needs periodic refresh — used as **main RAM** |
| **ROM** | Read-Only Memory | **No** | Stores permanent boot/firmware |
| **PROM** | Programmable ROM | No | Written **once** (OTP) |
| **EPROM** | Erasable PROM | No | Erased using **UV light** |
| **EEPROM** | Electrically Erasable PROM | No | Erased **electrically** (basis of Flash / SSD / BIOS chip) |

---

## 4. Number Systems & Storage Units

- **Units (Ascending — Dec 2025 Q89):** **`Bit < Nibble (4 bits) < Byte (8 bits) < KB < MB < GB < TB < PB`**.
- **Decimal (SI, base-10) vs Binary (IEC, base-2):**
  - **SI (storage labels / networks):** `1 KB = 1,000 B (10³)` · `1 MB = 10⁶ B` · `1 GB = 10⁹ B` · `1 TB = 10¹² B`.
  - **IEC (binary OS/RAM):** `1 KiB = 1,024 B (2¹⁰)` · `1 MiB = 1,048,576 B (2²⁰)` · `1 GiB = 1,073,741,824 B (2³⁰)` · `1 TiB = 2⁴⁰ B` · `1 PiB = 2⁵⁰ B`.
- **Number Systems *(Jan 2026 Q71, Dec 2025 Q79)*:**
  - **Binary** (base **2**: `0, 1`) · **Octal** (base **8**: `0–7` = **3 binary bits!**) · **Decimal** (base **10**: `0–9`) · **Hexadecimal** (base **16**: `0–9, A–F` = **4 binary bits!**).
  - *Quick conversion:* Decimal `10` = Binary `1010` = Octal `12` = Hex `A`. Binary `1111` = `15` = Hex `F`.

---

## 5. Input / Output, Hardware vs Software & Operating Systems

- **Input:** Keyboard, Mouse, Scanner, MICR, OCR, OMR, Barcode, Joystick, Microphone, Webcam.
  - **Modifier Keys *(Dec 2025 Q90)*:** `Ctrl, Alt, Shift` (used *with* other keys).
  - **Toggle Keys *(Dec 2025 Q91)*:** `Caps Lock, Num Lock, Scroll Lock` (switch state on/off).
- **Output:** Monitor, Speaker, Plotter, Projector, Printers:
  - **Impact Printers *(Jan 2026 Q90)*:** Strike ribbon on paper (*Dot Matrix, Daisy Wheel, Line*).
  - **Non-Impact Printers:** No physical contact (*Laser, Inkjet, Thermal* — quieter & faster).
- **System vs Application Software *(Dec 2025 Q85)*:**
  - **System:** OS (*Windows, Linux, macOS, Android*), BIOS/UEFI, Device Drivers, Translators (**Compiler** = whole program at once; **Interpreter** = line-by-line; **Assembler** = assembly→machine; **Linker** = merges object files; **Loader** = prepares object code in RAM for execution — *Jan 2026 Q76!*).
  - **Application:** MS Word, Excel, Chrome, Tally, Photoshop.
- **Booting Sequence:** Power ON → **BIOS/UEFI** → **POST** (*Power-On Self-Test*) → Bootloader (MBR/GPT) → **OS Kernel loads into RAM** → Desktop/Shell.
- **File Systems & Commands:** Windows = **NTFS** / FAT32 / exFAT; Linux = **ext4**; Change Windows file attributes/permissions = **`attrib`** *(Jan 2026 Q73)*; Linux = `chmod`.
- **Key File Extensions *(Dec 2025 Q98)*:** `.docx` (Word), `.xlsx` (Excel), `.pptx` (PowerPoint), `.pdf` (**Portable Document Format**, derived from PostScript), `.rtf` (Rich Text), `.mhtml` (single-file webpage), `.wps` (MS Works), `.csv` (comma-separated values).

---

## 6. MS Office & Top 35 Keyboard Shortcuts

### Core Formulas & Office Facts
- **Excel Formulas:** `=SUM(A1:A10)` (total) · `=AVERAGE(A1:A10)` (mean) · `=COUNT(A1:A10)` (counts *numbers only*; `COUNTA` counts non-empty) · `=IF(cond, true_val, false_val)` · `=VLOOKUP(key, table, col_idx, FALSE)` (vertical exact lookup).
- **Cell Reference *(Jan 2026 Q79)*:** Relative `A1` · **Absolute `$A$1`** (lock with **`F4`**!) · Mixed `$A1` / `A$1`.
- **Zoom Ranges:** **Word:** `10%–500%` · **Excel:** **`10%–400%`** *(Dec 2025 Q99!)* · **PowerPoint:** `10%–400%`.

### Top 35 MS Office & Windows Keyboard Shortcuts

| # | Shortcut | App | Action | # | Shortcut | App | Action |
| :-: | --- | --- | --- | :-: | --- | --- | --- |
| 1 | `Ctrl + C` | All | Copy | 19 | `Ctrl + 5` *(Jan 26)* | Word | 1.5 line spacing |
| 2 | `Ctrl + X` | All | Cut | 20 | `Ctrl + Shift + >` *(Jan 26)* | Word | Increase font size |
| 3 | `Ctrl + V` | All | Paste | 21 | `Shift + F3` | Word | Change text case |
| 4 | `Ctrl + Z` | All | Undo | 22 | `Ctrl + Enter` | Word | Insert page break |
| 5 | `Ctrl + Y` | All | Redo | 23 | `Shift + F12` *(Jan 26)* | Word | Save document |
| 6 | `Ctrl + S` | All | Save | 24 | `Ctrl + Shift + F6` *(Jan 26)* | Word | **Previous** open document (`Ctrl+F6` = Next) |
| 7 | `Ctrl + P` | All | Print | 25 | `F2` | Excel | Edit active cell |
| 8 | `Ctrl + A` | All | Select All | 26 | `F4` | Excel | Repeat / toggle `$A$1` |
| 9 | `Ctrl + F` | All | Find | 27 | `F5` | Excel | Go To dialog |
| 10 | `Ctrl + H` | All | Find & Replace | 28 | `Alt + =` | Excel | AutoSum (`=SUM()`) |
| 11 | `Ctrl + K` | All | Insert Hyperlink | 29 | `Ctrl + Shift + L` | Excel | Toggle Filters |
| 12 | `Ctrl + B / I / U` | All | Bold / Italic / Underline | 30 | `Ctrl + ;` | Excel | Insert current date |
| 13 | `Ctrl + N / O / W` | All | New / Open / Close | 31 | `F5` | PPT | Start Slide Show (start) |
| 14 | `F7` | Office | Spell Check | 32 | `Shift + F5` | PPT | Slide Show (current slide) |
| 15 | `F12` | Office | Save As dialog | 33 | `Ctrl + M` | PPT | Insert new slide |
| 16 | `Ctrl + E` | Word | Center align | 34 | `Ctrl + D` | PPT | Duplicate slide/object |
| 17 | `Ctrl + J` | Word | Justify align | 35 | `Win + L` / `Win + A` *(Dec 25)* | Win | Lock PC / Quick Settings (Action Center in Win 10) |
| 18 | `Ctrl + L / R` | Word | Left / Right align | — | — | — | — |

---

## 7. DBMS Basics (Database Management System)

- **DBMS** *(Dec 2025 Q81)*: Software managing a **collection of interrelated data** (e.g., MySQL, Oracle, PostgreSQL, MS Access).
- **Keys:** **Primary Key** (unique + NOT NULL identifier) · **Candidate Key** (all minimal unique options) · **Foreign Key** (links to another table's Primary Key — enforces referential integrity).
- **SQL Sub-languages:** **DDL** (*CREATE, ALTER, DROP, TRUNCATE*) · **DML** (*INSERT, UPDATE, DELETE*) · **DQL** (*SELECT*) · **DCL** (*GRANT, REVOKE*) · **TCL** (*COMMIT, ROLLBACK*).
- **ACID Properties:** **A**tomicity (all or nothing) · **C**onsistency (valid state) · **I**solation (concurrent transactions independent) · **D**urability (committed data survives crash).
- **ER Symbols *(Jan 2026 Q95)*:** Rectangle = **Entity** · Diamond = **Relationship** · Oval = **Attribute** · Underlined oval = **Key Attribute** · Double oval = **Multivalued Attribute**.

---

## 8. Computer Networks, Topologies & Devices

- **Scale:** **LAN** (room/office/campus, high speed, *Dec 2025 Q93*) < **MAN** (city) < **WAN** (country/globe, e.g., Internet).
- **Topologies:** **Bus** (single backbone cable) · **Star** (central hub/switch — easiest fault isolation) · **Ring** (closed loop) · **Mesh** (every node linked — highest redundancy) · **Tree / Hybrid**.
- **Devices:** **Hub** (L1, broadcasts to all) · **Repeater** (L1, boosts signal) · **Switch** (L2, learns **MAC** addresses) · **Router** (L3, forwards via **IP** addresses) · **Gateway** (connects dissimilar protocol networks) · **Modem** (Modulator–Demodulator: analog ↔ digital).
- **Transmission Media Speed (Ascending — Jan 2026 Q100):** **`Radio Waves < Unshielded Twisted Pair (UTP) < Co-axial Cable < Fiber Optic Cable`** (light pulses, immune to EMI).

---

## 9. OSI 7-Layer Model, TCP/IP, Ports & IPv4 vs IPv6

```mermaid
flowchart TB
    L7["L7 Application: HTTP, HTTPS, FTP, SMTP, DNS, DHCP"] --> L6["L6 Presentation: SSL/TLS, Encryption, JPEG"]
    L6 --> L5["L5 Session: NetBIOS, RPC, PPTP"]
    L5 --> L4["L4 Transport: TCP / UDP (Segments, Ports)"]
    L4 --> L3["L3 Network: IP, ICMP, Routers (Packets)"]
    L3 --> L2["L2 Data Link: Ethernet, Wi-Fi, Switch, MAC (Frames)"]
    L2 --> L1["L1 Physical: Cables, Hub, Repeater, Modem (Bits)"]
```

The OSI stack flows downward from user-facing applications (Layer 7) to raw electrical or optical bits on the wire (Layer 1). Each layer encapsulates data with its own header—turning messages into segments (L4), packets (L3), frames (L2), and bits (L1). The practical **TCP/IP 4-layer model** collapses Layers 5–7 into *Application*, keeps *Transport* (L4), renames *Network* (L3) to *Internet*, and merges Layers 1–2 into *Link*.

### Must-Know Protocols & Standard Port Numbers

| Protocol | Full Name | Transport | Default Port(s) | Core Job |
| --- | --- | :---: | :---: | --- |
| **HTTP** *(Dec 25 Q94)* | Hypertext Transfer Protocol | TCP | **80** | Unencrypted web pages |
| **HTTPS** | HTTP Secure (TLS/SSL) | TCP | **443** | Encrypted web traffic |
| **FTP** | File Transfer Protocol | TCP | **21** (control), **20** (data) | File upload/download |
| **SSH** | Secure Shell | TCP | **22** | Encrypted remote login *(Jan 26 Q78)* |
| **Telnet** | Teletype Network | TCP | **23** | Unencrypted remote login |
| **SMTP** | Simple Mail Transfer Protocol | TCP | **25** *(587 sub.)* | **Send** outgoing email |
| **DNS** | Domain Name System | UDP/TCP | **53** | Domain name → IP address |
| **DHCP** | Dynamic Host Config. Protocol | UDP | **67** (srv) / **68** (cli) | Auto-assign IP addresses |
| **POP3** | Post Office Protocol v3 | TCP | **110** *(995 SSL)* | Download email (single device) |
| **IMAP** | Internet Message Access Protocol | TCP | **143** *(993 SSL)* | Sync email on server (multi-device) |

### IPv4 vs IPv6 Comparison

| Feature | IPv4 | IPv6 |
| --- | --- | --- |
| **Bit Length** | **32-bit** | **128-bit** |
| **Address Count** | ~**4.29 billion** (`2³²`) | ~**3.4 × 10³⁸** (`2¹²⁸`) |
| **Notation** | **Dotted-decimal** (`192.168.1.1`) | **Hexadecimal with colons** (`2001:0db8::1`) |

- **Email Fields:** **`To`** (main recipient) · **`CC`** (*Carbon Copy* — everyone sees recipients) · **`BCC`** (*Blind Carbon Copy* — recipients are **hidden** from each other).

---

## 10. Cybersecurity & IT Act 2000

- **Malware Types:** **Virus** (needs host file + user action) · **Worm** (self-replicates across network, no host needed) · **Trojan** (disguised as legitimate app — e.g., *Beast*) · **Ransomware** (encrypts files, demands ransom) · **Spyware** (secretly tracks activity — e.g., *Zango*) · **Phishing** *(Dec 2025 Q84)* (fake bank/email link stealing passwords).
- **Defences:** **Firewall** (filters network traffic by rules) · **IDS** (Intrusion *Detection* — alerts only) · **IPS** (Intrusion *Prevention* — alerts **and blocks**) · **Antivirus** · **Encryption** (AES/DES — *DES = Block Cipher*, Dec 2025 Q87; SSL/TLS = HTTPS handshake) · **White/Black/Grey Hat & Hacktivists** *(Dec 2025 Q88)*.
- **IT Act 2000 Key Sections (amended 2008):**
  - **Sec 43:** Civil damages/compensation for unauthorized access/damage (**₹1 crore cap removed by IT Amendment Act, 2008**, eff. 27 Oct 2009).
  - **Sec 66:** **Hacking** / dishonest Sec 43 acts (up to 3 yrs / ₹5 lakh — *Jan 2026 Q75!*).
  - **Sec 66C:** Identity theft (password/e-signature; 3 yrs / ₹1 lakh).
  - **Sec 66D:** Online cheating by personation / phishing (3 yrs / ₹1 lakh).
  - **Sec 66E:** Violation of privacy (intimate imagery; 3 yrs / ₹2 lakh).
  - **Sec 66F:** **Cyber Terrorism** (**Life imprisonment**).
  - **Sec 67:** Publishing obscene material (3 yrs / ₹5 lakh first; 5 yrs / ₹10 lakh repeat).
  - **Sec 66A (Omitted):** Struck down in *Shreya Singhal v. Union of India* (2015); formally omitted by **Jan Vishwas Act, 2023** (IT Act provisions eff. **30 Nov 2023**). **DPDP Act, 2023:** Presidential assent **11 Aug 2023**.

---

## 11. Emerging Tech & Digital India

- **Cloud Computing (NIST SP 800-145 — 3 Service Models):**
  - **IaaS** (*Infrastructure* — user manages OS/apps; provider manages hardware/servers — e.g., EC2, Azure VMs).
  - **PaaS** (*Platform* — user manages own apps/data; provider manages OS/runtime/DB — e.g., App Engine, Heroku).
  - **SaaS** (*Software* — ready browser app; provider manages everything — e.g., Microsoft 365, Google Workspace, Gmail).
- **Core Emerging Terms:** **AI / LLM** (*Large Language Model* — predicts/generates text from transformer neural nets) · **IoT** (*Internet of Things* — sensor-linked physical devices) · **Blockchain** (decentralized, immutable distributed ledger using cryptographic hashes).
- **Digital India (launched 1 July 2015, MeitY):** **9 Pillars** (*Broadband Highways, Universal Mobile, Public Internet/CSCs, e-Governance, e-Kranti, Information for All, Electronics Manufacturing, IT for Jobs, Early Harvest*).
  - **Key DPI Flagships:** **DigiLocker** (verified cloud documents — **78 crore+ registered users** by late 2026, PIB), **UMANG** (unified central/state services app), **UPI** (NPCI real-time payments), **Bhashini** (AI multilingual translation).
- **IndiaAI Mission (approved 7 March 2024, MeitY):** **₹10,371.92 crore** outlay across **7 pillars**; initial **10,000+ GPU** target surpassed with **38,000+ GPUs** onboarded by 2026 (PIB), alongside the **AIKosh** dataset platform.

---

## Mnemonics

- **OSI 7 Layers (Bottom→Top): "Please Do Not Throw Sausage Pizza Away"** — **P**hysical · **D**ata Link · **N**etwork · **T**ransport · **S**ession · **P**resentation · **A**pplication.
- **CPU Cycle: "F-D-E-S":** **F**etch → **D**ecode → **E**xecute → **S**tore.
- **Storage Units: "Big Kids Make Great Tech Progress"** — **B**yte · **K**B · **M**B · **G**B · **T**B · **P**B.
- **Mail Ports: "S-P-I = 25-110-143":** **S**MTP (25, *Send*) · **P**OP3 (110) · **I**MAP (143).
- **Web & File Ports:** **F**TP **21** · **S**SH **22** · **T**elnet **23** · **D**NS **53** · **H**TTP **80** · **H**TTPS **443**.
- **IT Act 66 Trio:** **66** = Hacking · **66C** = **C**redential/ID theft · **66D** = **D**eceit/personation · **66E** = **E**xposure/privacy · **66F** = **F**ull cyber terror (life!).

---

## Related notes

- [[General_Kannada_Grammar_and_Usage]] — Paper 2 Kannada grammar (P2-1.1).
- [[General_Kannada_Sahitya_and_Poets]] — Paper 2 Kannada literature (P2-1.1).
- [[General_English_Grammar_and_Vocab]] — Paper 2 English (P2-2.1).
- [[Science_Tech_in_Karnataka_Administration]] — Karnataka DPI & e-governance portals (P1-1.13).
- [[Karnataka_History_and_Culture]] — General background (P1-1.6).

---

## Likely questions and PYQs

1. **[PYQ — KEA FDA Jan 2026 P2, Q75]** Section 66 of the IT Act, 2000 deals with: **Hacking**.
2. **[PYQ — KEA FDA Jan 2026 P2, Q79]** Which symbol is used for absolute cell reference in spreadsheets? **`$` (Dollar)**.
3. **[PYQ — KEA FDA Jan 2026 P2, Q89]** Statements on BIOS vs UEFI: **Both True** (BIOS slower/limited; UEFI faster/modern).
4. **[PYQ — KEA FDA Jan 2026 P2, Q92]** Correct CPU function order: **`Fetch → Decode → Execute → Store`**.
5. **[PYQ — KEA FDA Jan 2026 P2, Q100]** Media speed (increasing): **`Radio Waves → UTP → Co-axial Cable → Fiber Optic Cable`**.
6. **[PYQ — KEA FDA Dec 2025 P2, Q84 & Q94]** Fake bank email asking for password = **`Phishing`**; HTTP default port = **`80`**.
7. **[PYQ — KEA FDA Dec 2025 P2, Q89 & Q99]** Units descending: **`PB → TB → GB → MB → KB → Byte → Bit`**; Excel zoom range: **`10% to 400%`**.
8. **[Expected — Not PYQ]** Which cloud model gives users a ready-to-use browser app while the provider manages OS, runtime, and servers? *(Answer: **SaaS — Software as a Service**, e.g., Google Workspace / Microsoft 365).*

> [!summary] Quick revision
> - **Generations:** 1st **Vacuum Tube** · 2nd **Transistor** · 3rd **IC** · 4th **Microprocessor (VLSI)** · 5th **AI (ULSI)**.
> - **Memory Pyramid:** Registers → Cache (**SRAM**) → RAM (**DRAM**, volatile) → SSD/HDD → Optical/Tape.
> - **Units:** Bit → Nibble (4) → Byte (8) → KB → MB → GB → TB → PB (`KiB = 1024`, `KB = 1000`). **Octal = 3-bit, Hex = 4-bit.**
> - **Office:** Word zoom `10–500%`, Excel/PPT `10–400%`; `F2` edit · `F4` `$A$1` · `Alt+=` AutoSum · `Ctrl+Shift+L` filter · `F5`/`Shift+F5` PPT show · `F12` Save As.
> - **OSI 7 Layers:** Physical (Hub/L1) → Data Link (Switch/MAC/L2) → Network (Router/IP/L3) → Transport (TCP/UDP/L4) → Session → Presentation (SSL/TLS) → Application.
> - **Ports:** FTP `21` · SSH `22` · Telnet `23` · SMTP `25` · DNS `53` · DHCP `67/68` · HTTP `80` · POP3 `110` · IMAP `143` · HTTPS `443`.
> - **IPv4 vs IPv6:** **32-bit** dotted-decimal (~4.29B) vs **128-bit** hex colon (~3.4×10³⁸).
> - **Security:** **IT Act Sec 66** = Hacking · **66F** = Cyber Terrorism (life). **Cloud:** IaaS / PaaS / SaaS. **Digital India:** 1 Jul 2015 (9 pillars; DigiLocker, UMANG, UPI, Bhashini).
