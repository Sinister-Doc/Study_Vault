---
title: Computer Organization and Compiler Design
syllabus_refs: [P1-1.9]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources: [https://www.ibps.in/wp-content/uploads/CRP-RRBs-XV-notification_Revised.pdf, https://www.bankersadda.com/ibps-so-previous-year-question-paper/, https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus, https://www.oliveboard.in/blog/ibps-rrb-it-officer-quiz/, https://thevictorykey.com/rrb-so-it]
priority: normal
---

# Computer Organization and Compiler Design

> [!exam-focus]
> **How this topic is tested**: Computer Organization, Digital Logic, and Compiler Design contribute roughly **2–4 questions out of 40** in Professional Knowledge (*estimate, derived from 2022–2025 IBPS SO IT Mains PYQs*). IBPS frequently asks crisp conceptual or architecture questions: Indirect Addressing Mode, Cache Hit vs Dirty Bit, Program Counter register roles, CISC vs RISC statements, Intel 8089 I/O pin count, NFA-to-DFA subset construction, and linker/loader or compiler phase functions.

## Core explanation

### 1. Digital Logic, Combinational Circuits, and Sequential Circuits

- **Boolean Algebra Laws**:
  - Identity: $A + 0 = A$, $A \cdot 1 = A$; Null: $A + 1 = 1$, $A \cdot 0 = 0$.
  - Idempotent: $A + A = A$, $A \cdot A = A$; Absorption: $A + A\cdot B = A$, $A\cdot(A+B) = A$.
  - Distributive over OR: $A + (B\cdot C) = (A+B)(A+C)$; Consensus: $AB + \overline{A}C + BC = AB + \overline{A}C$.
  - **De Morgan's Theorems**: $\overline{A \cdot B} = \overline{A} + \overline{B}$ and $\overline{A + B} = \overline{A} \cdot \overline{B}$.
- **Universal Gates (`NAND`, `NOR`)**: Any Boolean expression can be built using only `NAND` or only `NOR` gates. Minimum `NAND` gates required: `NOT` (1), `AND` (2), `OR` (3), `XOR` (4), `XNOR` (5).
- **Karnaugh Maps (K-Maps)**: Graphical minimization of Sum-of-Products (SOP) or Product-of-Sums (POS) using Gray-code adjacency (`00, 01, 11, 10`). Groups must be powers of 2 ($1, 2, 4, 8, 16$); **Don't-Care (`X`)** cells are grouped only when they enlarge an existing prime implicant group.

#### Combinational vs Sequential Circuits

| Circuit | Type | Key Logic / Function | Size / Notes |
|---|---|---|---|
| **Half Adder** | Combinational | $S = A \oplus B$, $C = A \cdot B$ | Adds 2 bits; no carry-in |
| **Full Adder** | Combinational | $S = A \oplus B \oplus C_{in}$, $C_{out} = AB + BC_{in} + AC_{in}$ | Built from 2 Half Adders + 1 OR gate |
| **Multiplexer (MUX)** | Combinational | $2^n : 1$ data selector using $n$ select lines | Implements any $n$-variable Boolean function |
| **Decoder** | Combinational | $n : 2^n$ minterm generator (e.g., 3-to-8) | Built-in memory address decoding |
| **SR Flip-Flop** | Sequential | $Q_{next} = S + \overline{R}Q$; **$S=R=1$ is invalid/forbidden** | Basic 1-bit storage element |
| **JK Flip-Flop** | Sequential | Eliminates $1,1$ invalid state via **Toggle** ($Q_{next} = \overline{Q}$) | Level-triggered suffers **Race-Around**; solved by Master-Slave or Edge-trigger |
| **D Flip-Flop** | Sequential | $Q_{next} = D$ (Delay / Data latch) | Core building block of registers and SRAM buffers |
| **T Flip-Flop** | Sequential | $Q_{next} = T \oplus Q$ (Toggles when $T=1$) | Core building block of **binary counters** |

- **Registers & Counters**: Shift registers transfer data in `SISO`, `SIPO`, `PISO`, or `PIPO` modes. **Asynchronous (Ripple) counters** trigger flip-flops sequentially (propagation delay accumulates), whereas **Synchronous counters** share a common clock. A **Mod-$N$ counter** requires at least $\lceil \log_2 N \rceil$ flip-flops (for example, a Mod-10 BCD decade counter needs $\lceil \log_2 10 \rceil = 4$ flip-flops).

### 2. CPU Organization, Instruction Formats, Addressing Modes, and RISC vs CISC

- **Von Neumann vs Harvard**: Von Neumann shares one memory & bus for instructions and data (causing the Von Neumann bottleneck); Harvard uses physically separate instruction and data buses/memories (common in DSPs and L1 split I-Cache/D-Cache).
- **Special-Purpose CPU Registers** (as contrasted with General-Purpose Registers `R0–Rn`):
  - **Program Counter (`PC`)**: Holds the memory address of the **next instruction** to be fetched.
  - **Instruction Register (`IR`)**: Holds the **current instruction** being decoded/executed.
  - **Memory Address Register (`MAR`)**: Holds the target memory address for read/write.
  - **Memory Data/Buffer Register (`MDR`/`MBR`)**: Temporarily holds data fetched from or written to memory.
  - **Accumulator (`AC`)**: Stores ALU input operand and immediate arithmetic/logic result.
  - **Stack Pointer (`SP`)** and **Program Status Word (`PSW` / Flags)**: Track stack top and condition codes (`Zero`, `Carry`, `Overflow`, `Sign`).
- **Fetch–Decode–Execute Cycle**: Fetch instruction at `PC` → increment `PC` → decode opcode in `IR` → fetch operands via effective address → execute in `ALU` → write back result.
- **Instruction Formats**: **3-Address** (`ADD R1, R2, R3` — shortest program, largest instruction), **2-Address** (`ADD R1, R2`), **1-Address** (implicit `AC`, e.g., `ADD X`), **0-Address** (stack-based `ADD` popping top two stack operands).

#### Addressing Modes

| Addressing Mode | Where Operand Resides | Effective Address ($EA$) | Primary Use Case |
|---|---|---|---|
| **Implied** | Implicit in opcode (`CLC`, `CMA`) | None needed | Zero-operand instructions |
| **Immediate** | Inside the instruction field (`MOV R1, #5`) | Operand = literal constant | Initializing constants |
| **Direct (Absolute)** | Instruction holds memory address of operand | $EA = A$ | Accessing global/static variables |
| **Indirect** | Instruction holds address of a memory location **storing the $EA$** | $EA = [A]$ (two memory reads) | Implementing pointers |
| **Register** | Inside a CPU register (`ADD R1, R2`) | $EA = R$ | Fastest operand access |
| **Register Indirect** | Register holds memory address of operand | $EA = [R]$ | Array/pointer traversal |
| **Indexed / Base-Register** | Base register / Index register + offset $A$ | $EA = A + [IX]$ or $[BR] + A$ | Array indexing / relocatable code |
| **PC-Relative** | Relative to current Program Counter | $EA = [PC] + A$ | Position-independent branches/loops |

#### RISC vs CISC Comparison

| Parameter | RISC (Reduced Instruction Set) | CISC (Complex Instruction Set) |
|---|---|---|
| **Instruction Complexity** | Simple, single-cycle, fixed-length instructions | Complex multi-step instructions, variable length |
| **Control Unit** | **Hardwired control unit** (simpler, faster) | **Microprogrammed control unit** (complex hardware) |
| **Memory Access** | Strictly **Load/Store architecture** | Direct memory-to-memory arithmetic allowed |
| **Registers & Pipelining** | Large general-purpose register file; easy pipelining | Fewer registers; complex hardware prioritizes hardware over compiler |
| **Examples** | ARM, RISC-V, MIPS, SPARC | Intel x86 / x86-64, VAX, Motorola 68000 |

### 3. Memory Hierarchy, Cache Mapping, and I/O / Pipelining

- **Cache Hit vs Miss & Effective Access Time**: When requested data resides in cache (**Cache Hit**), it is served directly at cache speed $T_c$. Otherwise (**Cache Miss**), it must be fetched from main memory $T_m$. With hit ratio $h$:
  $$T_{\text{eff}} = h \cdot T_c + (1 - h) \cdot (T_c + T_m) \quad \text{(hierarchical lookup)}$$
- **Cache Mapping Techniques**:
  1. **Direct Mapping**: Main memory block $B_j$ maps to exactly one cache line $j \bmod N$. Address splits into `[Tag | Line Index | Block Offset]`. Cheap hardware, highest **conflict misses**.
  2. **Fully Associative Mapping**: Any memory block fits in any cache line. Address splits into `[Tag | Block Offset]`. Requires parallel hardware comparators for all lines; zero conflict misses.
  3. **$k$-Way Set-Associative Mapping**: Cache lines grouped into $S = N/k$ sets; block $B_j$ maps to Set $(j \bmod S)$ and occupies any of the $k$ lines in that set. Address splits into `[Tag | Set Index | Block Offset]`.
- **Write Policies & Dirty Bit**: **Write-Through** updates both cache and main memory immediately (slower writes, always consistent). **Write-Back** updates only the cache and sets the **Dirty Bit** (`1`) to mark pages/blocks modified in memory that have not yet been written back to main memory/disk—reducing memory traffic.
- **3 C's of Cache Misses**: **Compulsory (Cold)** (first-ever access), **Capacity** (cache too small for working set), **Conflict** (mapping collision in direct/set-associative caches).
- **Memory Interleaving**: Distributes consecutive addresses across independent memory banks (**Low-order interleaving**) to enable parallel burst access.

#### I/O Modes and Instruction Pipelining

- **I/O Transfer Modes**:
  1. **Programmed I/O**: CPU busy-waits polling status flag; wastes CPU cycles.
  2. **Interrupt-Driven I/O**: Device asserts IRQ line when ready; CPU runs ISR (Vectored interrupts carry device address; Priority interrupts use Daisy Chaining or a Priority Interrupt Controller).
  3. **DMA (Direct Memory Access)**: Dedicated **DMA Controller** (e.g., Intel 8237 or the **40-pin Intel 8089 I/O processor**) transfers blocks directly between I/O and RAM via **Burst Mode** (holds bus until done) or **Cycle Stealing** (transfers one word per stolen bus cycle), interrupting CPU only on completion.
- **5-Stage RISC Pipeline**: `IF` (Instruction Fetch) → `ID` (Instruction Decode) → `EX` (Execute) → `MEM` (Memory Access) → `WB` (Write Back). For $k$ stages, $n$ instructions, and clock cycle $\tau$, execution takes $(k + n - 1)\tau$, yielding ideal speedup $S \to k$ as $n \to \infty$.
- **Pipeline Hazards**:
  - **Structural Hazard**: Two instructions require the same hardware resource (solved by split I-cache/D-cache).
  - **Data Hazard**: Dependency across overlapping instructions — **`RAW`** (Read After Write — true dependency), **`WAR`** (Write After Read — anti), **`WAW`** (Write After Write — output); mitigated by **Operand Forwarding (Bypassing)**, **Register Renaming**, or pipeline stalls.
  - **Control Hazard**: Conditional branch alters `PC`; mitigated by **Branch Prediction**, **Branch Target Buffer (BTB)**, and **Delayed Branching**.

### 4. Compiler Design, Automata, and Toolchain

A compiler translates a high-level source program into target machine code across six sequential phases, split into a machine-independent **Front-End** (Phases 1–4) and a machine-dependent **Back-End** (Phases 5–6), both interacting with the **Symbol Table** and **Error Handler**.

```mermaid
flowchart TD
  SRC["Source Code"] --> LEX["1. Lexical Analysis (DFA / Tokens)"]
  LEX --> SYN["2. Syntax Analysis (CFG / Parse Tree)"]
  SYN --> SEM["3. Semantic Analysis (Types / Symbol Table)"]
  SEM --> ICG["4. Intermediate Code Gen (3-Address Code)"]
  ICG --> OPT["5. Code Optimization (Dead Code / Folding)"]
  OPT --> TCG["6. Target Code Gen (Registers / Machine Code)"]
  TCG --> LNK["Linker (Resolve External Symbols)"]
  LNK --> LDR["Loader (Relocate into RAM)"]
```

The diagram tracks source translation from character stream to running memory image. Lexical analysis applies Regular Expressions and DFAs to tokenize input, Syntax and Semantic phases verify grammar and type rules, Intermediate Code and Optimization improve machine-independent efficiency, Target Code Generation allocates physical CPU registers, and the Linker/Loader combine object modules and load the executable into RAM.

#### Compiler Phases & Automata Theory Highlights

1. **Lexical Analysis (Scanner)**: Strips whitespace/comments and groups characters into **Tokens** using Regular Expressions and **Finite Automata** (DFA). Converting an **$\epsilon$-NFA to a DFA via Subset Construction** computes $\epsilon$-closures for reachable subsets only.
2. **Syntax Analysis (Parser)**: Validates token order against a **Context-Free Grammar (CFG)** to produce a Parse Tree.
   - **Top-Down Parsers** (`LL(1)` Predictive / Recursive Descent): Cannot handle **left recursion** ($A \to A\alpha$) or ambiguity; requires left-factoring.
   - **Bottom-Up Parsers** (Shift-Reduce: Operator Precedence, `LR(0)`, `SLR(1)`, `LALR(1)`, `CLR(1)`): Power hierarchy is $\text{LR}(0) \subset \text{SLR}(1) \subset \text{LALR}(1) \subset \text{CLR}(1)$.
3. **Semantic Analysis**: Type checking, scope resolution, and annotating syntax trees using Attribute Grammars.
4. **Intermediate Code Generation**: Produces **Three-Address Code (TAC)**, Syntax Trees, or Directed Acyclic Graphs (**DAGs** for common subexpression elimination) represented via Quadruples, Triples, or Indirect Triples.
5. **Code Optimization**: Constant folding, dead code elimination, strength reduction, common subexpression elimination, loop-invariant code motion.
6. **Target Code Generation**: Instruction selection and **Register Allocation** (graph coloring).
- **Linker vs Loader**: **Linker** merges multiple `.o`/`.obj` object files and resolves external library symbols (Static linking embeds code; Dynamic linking `.dll`/`.so` resolves at load/run time). **Loader** performs **allocation, relocation, and loading** of the executable into main memory for execution.

## Mnemonics

- **5-Stage Pipeline ("I Drink Every Morning Water")**: **I**F → **I**D → **E**X → **M**EM → **W**B.
- **3 Pipeline Hazards ("S-D-C")**: **S**tructural (hardware clash), **D**ata (`RAW`/`WAR`/`WAW`), **C**ontrol (branches).
- **6 Compiler Phases ("Lazy Students Sleep In Open Tents")**: **L**exical → **S**yntax → **S**emantic → **I**ntermediate Code → **O**ptimization → **T**arget Code.
- **RISC vs CISC**: **RISC** = **R**educed complexity, **H**ardwired CU, Load/Store; **CISC** = **C**omplex hardware, Microprogrammed CU (NOT simpler CU).

## Related notes

- [[Programming in C and OOPs]]
- [[Operating Systems and Linux]]
- [[Computer Fundamentals Hardware and Memory]]
- [[Number Systems Logic and Abbreviations]]
- [[Software Engineering and Testing]]
- [[Data Structures and Algorithms]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (`2023`, IBPS SO IT Mains, Q1 & Q42 / Adda247 2023 PDF)**: In indirect addressing mode, what does the address field contain (**the address of a memory location storing the effective address**)? What happens during a cache hit (**requested data is retrieved directly from cache memory**)? Source: [IBPS SO IT PYQs](https://www.bankersadda.com/ibps-so-previous-year-question-paper/).
- **PYQ (`2022`, IBPS SO IT Mains, Q5, Q19, Q27, Q50, Q54 / Adda247 2022 PDF)**: Convert a 3-state $\epsilon$-NFA to its reachable DFA subsets (`{{q0}, {q1}, {q1,q2}}`); Intel 8089 I/O processor pin count (`40`); register storing next instruction address (`Program Counter`); CISC statement check (`1: True` complex multi-task instructions, `2: False` simpler control units, `3: True` prioritizes hardware over software); purpose of Dirty Bit (`pages modified in memory but not written to disk`). Source: [IBPS SO IT PYQs](https://www.bankersadda.com/ibps-so-previous-year-question-paper/).
- **Expected (`P1-1.9`, source: https://www.oliveboard.in/blog/ibps-rrb-it-officer-quiz/)**: Compare the parser power hierarchy (`CLR(1) > LALR(1) > SLR(1) > LR(0)`), identify which hazard is resolved by operand forwarding (`RAW` Data Hazard), and calculate the minimum flip-flops for a Mod-16 or Mod-10 counter ($4$ flip-flops).

> [!summary] Quick revision
> - **`NAND` and `NOR`** are universal gates; `JK` flip-flop resolves SR invalid state (`1,1`) via toggle (`Master-Slave` prevents race-around).
> - **`PC`** holds address of **next** instruction; **`IR`** holds **current** instruction; **`MAR`** holds memory address; **`MDR`** buffers memory data.
> - **Indirect Addressing** stores a pointer to the effective address ($EA = [A]$); **RISC** uses hardwired CU + Load/Store, whereas **CISC** uses microprogrammed CU.
> - **Dirty Bit** marks modified cache/memory blocks awaiting write-back; **3 Cache Misses** = Compulsory, Capacity, Conflict.
> - **DMA** offloads bulk memory transfers from the CPU via **Burst** or **Cycle Stealing** modes.
> - **Compiler**: Lexical (DFA) → Syntax (CFG/LL/LR) → Semantic (Types) → Intermediate (TAC/DAG) → Optimization → Target Code; **Linker** resolves symbols, **Loader** relocates into RAM.
