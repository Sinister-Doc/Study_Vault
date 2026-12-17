---
title: Number Systems Logic and Abbreviations
syllabus_refs: [P1-5.2]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources: [https://www.ibps.in/wp-content/uploads/CRP-RRBs-XV-notification_Revised.pdf, https://www.bankersadda.com/wp-content/uploads/multisite/2025/12/09183310/IBPS-RRB-Computer-Capsule-2025-PO-and-Clerk.pdf, https://www.adda247.com/jobs/ibps-rrb-previous-year-question-paper/, https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus, https://www.bankersadda.com/ibps-so-previous-year-question-paper/]
priority: high
---

# Number Systems Logic and Abbreviations

> [!exam-focus]
> **How this topic is tested**: Number Systems, Data Units, Logic Gates, Programming Translators, and IT/Banking Abbreviations account for roughly **6–8 questions out of 40** in Computer Knowledge (*estimate, derived from 2023–2025 RRB PO/Clerk Mains and Scale-II booklets*). Expect fast 15–20 second calculation questions (Binary ↔ Decimal ↔ Hexadecimal, 1's/2's complement), hex alphabet count (`6`), octal base (`8`), nibble size (`4 bits`), logic gate classification (`AND/OR/NOT` basic vs `NAND/NOR` universal), translator roles (`Assembler/Compiler/Interpreter`), and full forms (`EEPROM`, `MICR`, `POP3`, `SMTP`, `BIOS`).

## Core explanation

### 1. Number Systems, Base Conversions, and Binary Arithmetic

A positional number system is defined by its **Radix (Base) $r$**, using digits $0$ through $r-1$:

| Number System | Base (Radix) | Valid Symbols | Bits per Digit | Common Computing Use |
|---|---|---|---|---|
| **Binary** | $2$ | `0, 1` | $1$ bit | Hardware voltage levels, machine instructions |
| **Octal** | $8$ | `0, 1, 2, 3, 4, 5, 6, 7` | $3$ bits ($2^3=8$) | Compact UNIX/Linux `chmod` permissions (`755`) |
| **Decimal** | $10$ | `0–9` | — | Human arithmetic |
| **Hexadecimal** | $16$ | `0–9` + **6 Letters `A–F`** (`10–15`) | $4$ bits ($2^4=16$) | Memory addresses, MAC (`48-bit`), IPv6 (`128-bit`), RGB colors |

#### 4-Bit Binary ↔ Octal ↔ Hexadecimal Reference (`0` to `15`)

| Decimal | Binary (4-bit) | Octal | Hex | Decimal | Binary (4-bit) | Octal | Hex |
|---|---|---|---|---|---|---|---|
| `0` | `0000` | `0` | `0` | `8` | `1000` | `10` | `8` |
| `1` | `0001` | `1` | `1` | `9` | `1001` | `11` | `9` |
| `2` | `0010` | `2` | `2` | `10` | `1010` | `12` | **`A`** |
| `3` | `0011` | `3` | `3` | `11` | `1011` | `13` | **`B`** |
| `4` | `0100` | `4` | `4` | `12` | `1100` | `14` | **`C`** |
| `5` | `0101` | `5` | `5` | `13` | `1101` | `15` | **`D`** |
| `6` | `0110` | `6` | `6` | `14` | `1110` | `16` | **`E`** |
| `7` | `0111` | `7` | `7` | `15` | `1111` | `17` | **`F`** |

#### Fast Conversion Rules

- **Decimal → Binary/Octal/Hex**: Repeatedly divide the integer part by the target base $r$ and read remainders **bottom-to-top** (MSB first). For fractional parts, repeatedly multiply by $r$ and read integer parts **top-to-bottom**.
  - *Example*: $(42)_{10} \to 32 + 8 + 2 = (101010)_2$.
- **Any Base → Decimal**: Sum of $\text{Digit}_i \times r^i$.
  - *Example*: $(1\text{A}2)_{16} = 1\cdot 16^2 + 10\cdot 16^1 + 2\cdot 16^0 = 256 + 160 + 2 = 418_{10}$.
- **Binary ↔ Octal (Group by 3)** and **Binary ↔ Hex (Group by 4)** from the binary point outward:
  - *Example*: $(1\text{B}0)_{16} = 0001\ 1011\ 0000_2$; $(10111010)_2 = 1011\ 1010_2 = (\text{BA})_{16}$.
- **Octal ↔ Hexadecimal**: Always convert **Octal → Binary (3-bit groups) → regroup into 4-bit groups → Hex** (never convert straight through Decimal unless necessary).
- **1's and 2's Complement**:
  - **1's Complement**: Invert every bit (`0→1`, `1→0`). Has two representations of zero (`+0` and `-0`).
  - **2's Complement**: Take **1's Complement + `1`** (or copy bits from right up to and including the first `1`, then flip all remaining bits left). Standard modern representation for signed integers; $n$ bits cover **$-2^{n-1}$ to $+2^{n-1}-1$** with one unique zero.

```mermaid
flowchart LR
  DEC["Decimal (Base 10)"] -->|"Divide by 2 / Sum 2^k"| BIN["Binary (Base 2)"]
  BIN -->|"Group 3 Bits"| OCT["Octal (Base 8)"]
  BIN -->|"Group 4 Bits"| HEX["Hexadecimal (Base 16)"]
  OCT <-->|"Bridge via Binary"| HEX
```

The conversion graph highlights Binary as the universal pivot across bases. Grouping binary bits in threes converts instantly to Octal (`2^3 = 8`) while grouping in fours converts to Hexadecimal (`2^4 = 16`), allowing Octal-to-Hex conversions without intermediate base-10 arithmetic.

### 2. Storage Units and Character Encoding Standards

#### Digital Storage Hierarchy (Binary IBPS Convention vs SI)

| Unit | Symbol | Binary Value (IBPS Standard) | Power of 2 | Decimal SI Equivalent (Drive Vendors) |
|---|---|---|---|---|
| **Bit** | `b` | Smallest unit (`0` or `1`) | $2^0$ | — |
| **Nibble** | — | **`4` bits** (half a byte) | $2^2$ | — |
| **Byte (Octet)** | `B` | **`8` bits** (1 character in ASCII) | $2^3$ | — |
| **Kilobyte / Kibibyte** | `KB` / `KiB` | **`1,024` Bytes** | $2^{10}$ B | $10^3 = 1,000$ B |
| **Megabyte / Mebibyte** | `MB` / `MiB` | **`1,024` KB** (`1,048,576` B) | $2^{20}$ B | $10^6$ B |
| **Gigabyte / Gibibyte** | `GB` / `GiB` | **`1,024` MB** | $2^{30}$ B | $10^9$ B |
| **Terabyte / Tebibyte** | `TB` / `TiB` | **`1,024` GB** | $2^{40}$ B | $10^{12}$ B |
| **Petabyte / Pebibyte** | `PB` / `PiB` | **`1,024` TB** | $2^{50}$ B | $10^{15}$ B |
| **Exabyte / Exbibyte** | `EB` / `EiB` | **`1,024` PB** | $2^{60}$ B | $10^{18}$ B |
| **Zettabyte / Zebibyte** | `ZB` / `ZiB` | **`1,024` EB** | $2^{70}$ B | $10^{21}$ B |
| **Yottabyte / Yobibyte** | `YB` / `YiB` | **`1,024` ZB** | $2^{80}$ B | $10^{24}$ B |

*(Exam rule: unless an IBPS question specifically asks about IEC `KiB` vs SI `KB` `1000`, treat `1 KB = 1024 Bytes`, `1 MB = 1024 KB`, etc.)*

#### Character Encoding Systems

- **BCD (Binary Coded Decimal)**: Encodes each decimal digit `0–9` into a **4-bit** binary nibble (`0000`–`1001`).
- **ASCII (American Standard Code for Information Interchange)**: Standard **7-bit** code representing $2^7 = 128$ characters (**Extended ASCII** uses **8 bits** = 256 characters). Key ASCII decimal values: `'0' = 48`, **`'A' = 65`**, **`'a' = 97`** (`'a' - 'A' = 32`).
- **EBCDIC (Extended Binary Coded Decimal Interchange Code)**: **8-bit** (256 chars) proprietary code developed by **IBM** for mainframes.
- **Unicode (`UTF-8`, `UTF-16`, `UTF-32`)**: Universal global character set supporting all world scripts (including Devanagari/Indic scripts and emojis). **`UTF-8`** uses variable 1–4 bytes and is backward-compatible with 7-bit ASCII.

### 3. Logic Gates Truth Table and Translators

- **Basic Gates**: **`AND`**, **`OR`**, **`NOT`** (all Boolean functions can be expressed using these three).
- **Universal Gates**: **`NAND`** and **`NOR`** (either gate alone can construct `NOT`, `AND`, `OR`, `XOR`, and any digital circuit).
- **Exclusive / Derived Gates**: **`XOR`** (outputs `1` when inputs are **different**; used in parity checks and half adders) and **`XNOR`** (equivalence gate; outputs `1` when inputs are **identical**).

| $A$ | $B$ | `NOT A` | `AND` ($A \cdot B$) | `OR` ($A + B$) | `NAND` ($\overline{AB}$) | `NOR` ($\overline{A+B}$) | `XOR` ($A \oplus B$) | `XNOR` ($\overline{A \oplus B}$) |
|---|---|---|---|---|---|---|---|---|
| `0` | `0` | `1` | `0` | `0` | `1` | `1` | `0` | `1` |
| `0` | `1` | `1` | `0` | `1` | `1` | `0` | `1` | `0` |
| `1` | `0` | `0` | `0` | `1` | `1` | `0` | `1` | `0` |
| `1` | `1` | `0` | `1` | `1` | `0` | `0` | `0` | `1` |

#### Language Generations & Translators

- **1GL (Machine Language)**: Binary `0` and `1`; **understood directly by CPU without translation**.
- **2GL (Assembly Language)**: Human-readable mnemonics (`MOV`, `ADD`); translated by an **Assembler**.
- **3GL (High-Level Languages)**: Machine-independent, English-like (`C`, `C++`, `Java`, `Python`, **`FORTRAN`** [Formula Translation — scientific], **`COBOL`** [Common Business Oriented Language — business/banking records], `BASIC`, `Pascal`).
- **4GL / 5GL**: Declarative/query languages (**`SQL`**) and AI/constraint logic (`Prolog`).
- **Compiler vs Interpreter**:
  - **Compiler**: Translates the **entire source program** into machine/object code in one pass, lists all syntax errors together, and produces a fast standalone executable (`C`, `C++`).
  - **Interpreter**: Translates and executes **line-by-line**, halts immediately at the first error, and uses less memory but runs slower (`Python`, classic `BASIC`).
  - **Linker & Loader**: **Linker** combines object modules and libraries into one executable; **Loader** places the executable into RAM for CPU execution.

### 4. High-Yield IT and Banking Abbreviations Table

| Acronym | Exact Expansion | Exam Context |
|---|---|---|
| **ALU / CU** | Arithmetic Logic Unit / Control Unit | Core CPU execution and sequencing units |
| **ASCII / EBCDIC** | American Standard Code for Information Interchange / Extended BCD Interchange Code | 7-bit (128) vs 8-bit IBM mainframe character encoding |
| **BIOS / POST / CMOS** | Basic Input Output System / Power-On Self-Test / Complementary Metal-Oxide Semiconductor | Firmware in ROM, hardware boot test, settings RAM |
| **EEPROM / SRAM / DRAM** | Electrically Erasable Programmable ROM / Static RAM / Dynamic RAM | Non-volatile flash base; Cache SRAM vs Main DRAM |
| **SMPS / UPS** | Switched-Mode Power Supply / Uninterruptible Power Supply | PC DC regulation vs battery outage backup |
| **HDMI / VGA / USB** | High-Definition Multimedia Interface / Video Graphics Array / Universal Serial Bus | Digital AV, analog video, universal hot-plug |
| **DPI / PPM / MIPS** | Dots Per Inch / Pages Per Minute / Million Instructions Per Second | Image/print resolution, printer speed, CPU rate |
| **HTTP / HTTPS / HTML** | Hypertext Transfer Protocol (Secure) / Hypertext Markup Language | Web transport (80/443) and webpage markup |
| **FTP / SMTP / POP3 / IMAP** | File Transfer Protocol / Simple Mail Transfer Protocol / Post Office Protocol v3 / Internet Message Access Protocol | File transfer (20/21), send mail (25), retrieve mail (110/143) |
| **DNS / DHCP / ARP / NAT** | Domain Name System / Dynamic Host Configuration Protocol / Address Resolution Protocol / Network Address Translation | Name→IP (53), IP lease (67/68), IP→MAC, Private↔Public IP |
| **MAC / IP / TCP / UDP** | Media Access Control / Internet Protocol / Transmission Control Protocol / User Datagram Protocol | 48-bit physical NIC ID; 32/128-bit logical; reliable vs fast transport |
| **VPN / TLS / SSL** | Virtual Private Network / Transport Layer Security / Secure Sockets Layer | Encrypted tunnel & HTTPS cryptographic layer |
| **URL / ISP / ICANN** | Uniform Resource Locator / Internet Service Provider / Internet Corporation for Assigned Names and Numbers | Web address, connectivity provider, domain/IP authority |
| **MICR / OCR / OMR / BCR** | Magnetic Ink Character Recognition / Optical Character Recognition / Optical Mark Recognition / Bar Code Reader | Cheques, editable scan text, exam bubbles, barcode lines |
| **NEFT / RTGS / IMPS / UPI** | National Electronic Funds Transfer / Real Time Gross Settlement / Immediate Payment Service / Unified Payments Interface | Indian bank clearing & NPCI instant payment rails |
| **IFSC / MMID / CTS** | Indian Financial System Code / Mobile Money Identifier / Cheque Truncation System | 11-char branch code, 7-digit IMPS ID, image cheque clearing |
| **DBMS / SQL / ACID** | Database Management System / Structured Query Language / Atomicity Consistency Isolation Durability | Relational database storage, querying, transaction guarantees |
| **GIGO / WYSIWYG / API** | Garbage In, Garbage Out / What You See Is What You Get / Application Programming Interface | Input accuracy rule, visual editor, software contract |

## Mnemonics

- **Storage Chain ("Bit Nibble Byte, Kick My Giant Tiger's Paw Every Zillion Years")**: **B**it → **N**ibble (4b) → **B**yte (8b) → **K**B → **M**B → **G**B → **T**B → **P**B → **E**B → **Z**B → **Y**B.
- **ASCII Anchors**: **`'0'` = `48`**, **`'A'` = `65`**, **`'a'` = `97`** (add 32 for lowercase).
- **Basic vs Universal Gates**: **B**asic = `AND, OR, NOT` (alphabetical `A-N-O`); **U**niversal = `NAND, NOR` (both start with **`N`** and combine `NOT`).
- **Hex Letters**: `0–9` (10 digits) + **`A–F` (6 letters)** = 16 symbols (`A=10, B=11, C=12, D=13, E=14, F=15`).

## Related notes

- [[Computer Fundamentals Hardware and Memory]]
- [[Computer Organization and Compiler Design]]
- [[Operating Systems Extensions and Shortcuts]]
- [[Networking Internet Ports and Cyber Hygiene]]
- [[Digital Payments and NPCI Systems]]
- [[Programming in C and OOPs]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (`2025`, IBPS RRB Clerk Mains, Q19, Q20, Q23, Q31, Q39 / Adda247 2025 PDF)**: How many alphabetic characters are in Hexadecimal (`6`); base of Octal (`8`); category of Python/C++/Java (`High-level programming languages`); basic logic gates (`AND, OR, NOT`); role of Assembler (`converts assembly language into machine code`). Source: [IBPS RRB PYQs](https://www.adda247.com/jobs/ibps-rrb-previous-year-question-paper/).
- **PYQ (`2025`, IBPS RRB PO Mains, Dec 28, 2025, Q16 / Adda247 2025 PDF)**: Which programming language was developed as a third-generation high-level language (`COBOL`)? Source: [IBPS RRB PYQs](https://www.adda247.com/jobs/ibps-rrb-previous-year-question-paper/).
- **PYQ (`2024` & `2023`, IBPS RRB PO/Clerk, Capsule Q32, Q44, Q29, Q35, Q54)**: Half a byte is called a **Nibble** (`4 bits`); $(101010)_2 = \mathbf{42}_{10}$; universal gates are **`NAND` and `NOR`**; descending storage order is **`TB > GB > MB > KB`**. Source: [Adda Computer Capsule 2025](https://www.bankersadda.com/wp-content/uploads/multisite/2025/12/09183310/IBPS-RRB-Computer-Capsule-2025-PO-and-Clerk.pdf).
- **PYQ (`2023`, IBPS SO IT Mains, Q6 / Adda247 2023 PDF)**: Binary equivalent of Hexadecimal `1B0` (`000110110000`). Source: [IBPS SO IT PYQs](https://www.bankersadda.com/ibps-so-previous-year-question-paper/).
- **Expected (`P1-5.2`, source: https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus)**: Convert $(345)_8$ to hexadecimal via binary (`0E5`), find the 2's complement of `00101100` (`11010100`), and distinguish `ASCII` (7-bit) from `EBCDIC` (8-bit IBM) and `UTF-8`.

> [!summary] Quick revision
> - **Radix**: Binary (`2`), Octal (`8`, 3-bit groups), Decimal (`10`), Hexadecimal (`16`, 4-bit groups, `0–9` + **6 letters `A–F`**).
> - **Storage**: **1 Nibble = 4 bits**; **1 Byte = 8 bits**; `1 KB = 1,024 B`; `1 MB = 1,048,576 B`; order `Bit < Nibble < Byte < KB < MB < GB < TB < PB < EB < ZB < YB`.
> - **Codes**: **ASCII** = 7-bit (128 chars; Extended 8-bit = 256); **EBCDIC** = 8-bit IBM; **Unicode UTF-8** = global variable-width standard.
> - **Logic Gates**: **Basic** = `AND, OR, NOT`; **Universal** = `NAND, NOR`; **`XOR`** outputs `1` only when inputs differ.
> - **Translators**: CPU executes **Machine Language** directly; **Assembler** translates Assembly; **Compiler** translates entire HLL program at once; **Interpreter** runs line-by-line.
