---
title: Operating Systems and Linux
syllabus_refs: [P1-1.2]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources:
  - https://www.oliveboard.in/ibps-rrb-it-officer-syllabus/
  - https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus
  - https://thevictorykey.com/rrb-so-it/professional-knowledge-questions
  - https://www.bankersadda.com/ibps-so-previous-year-question-paper/
priority: high
---

# Operating Systems and Linux

> [!exam-focus]
> **Weightage & Trend**: Expect **4–7 questions** combining core OS numericals (CPU Scheduling TAT/WT, Banker's Algorithm, Page Replacement, Disk Scheduling) with OS concepts (Fragmentation, Thrashing, `fork()`, Dirty Bit) and practical **Linux/UNIX commands & shell variables** (estimate derived from IBPS SO IT 2024–2025 & RRB SO IT 2016/2024 recall analyses; Adda247's 2025 SO IT analysis noted 4 direct OS + Linux questions, while 2022–2024 cycles added Banker's Algorithm, Disk Scheduling, and Bash scripting).
> **Question Styles**: Short Gantt-chart numericals (SJF/FCFS/RR), safety-sequence checks via Banker's matrix, memory fragmentation/TLB concepts, Linux CLI flags (`ls -t`, `chmod`, `du`, `uname -v`), and special shell parameters (`$?`, `$$`, `$!`).
> **Typical Traps**: Mixing up Waiting Time vs Turnaround Time (`TAT = CT - AT`, `WT = TAT - BT`); confusing External Fragmentation (Contiguous allocation & Segmentation) with Internal Fragmentation (Paging & Fixed partitions); thinking `chmod 644` gives execute permission; confusing `df` (filesystem blocks) with `du` (file/directory usage).

## Core explanation

### 1. OS Architecture, System Calls, Processes & Threads

An **Operating System** manages hardware resources and acts as an intermediary via **dual-mode execution** (User Mode `bit=1` vs Kernel Mode `bit=0`). Programs cross into kernel space via **System Calls** (software interrupts/traps).

- **Kernel Architectures**: **Monolithic** (all OS services in kernel space — fast, e.g., Linux), **Microkernel** (minimal IPC/scheduling in kernel, drivers in user space — modular/fault-isolated, slower due to message passing, e.g., Mach/QNX), **Hybrid** (Windows NT, macOS XNU).
- **`fork()` System Call (UNIX/Linux)**: Creates an exact child process copy (Copy-on-Write).
  - Returns **`0`** to the **child** process.
  - Returns **positive integer (child's PID)** to the **parent** process.
  - Returns **`-1` (negative)** to the parent if creation fails.
  - Calling `fork()` $n$ consecutive times unconditionally yields **$2^n$ total processes** ($2^n - 1$ newly created children).

#### Process States, Schedulers & PCB

The **Process Control Block (PCB)** stores Process ID, Program Counter, CPU Registers, Process State, Scheduling priority, Memory pointers (page table base), and Open file descriptors. A **Context Switch** saves the outgoing process's PCB and loads the incoming PCB (pure overhead, no useful CPU work).

```mermaid
flowchart LR
  NEW["New (Job Pool)"] -->|"Long-Term Scheduler"| RDY["Ready Queue"]
  RDY -->|"Short-Term Dispatch"| RUN["Running (CPU)"]
  RUN -->|"Time Quantum Expired"| RDY
  RUN -->|"I/O or Event Wait"| WAIT["Waiting / Blocked"]
  WAIT -->|"I/O Completed"| RDY
  RDY -->|"Swap Out (Medium-Term)"| SRDY["Suspended Ready"]
  SRDY -->|"Swap In"| RDY
  WAIT -->|"Swap Out (Medium-Term)"| SWait["Suspended Blocked"]
  SWait -->|"Swap In"| WAIT
  RUN -->|"exit()"| TERM["Terminated"]
```

The seven-state process lifecycle diagram maps the transitions between memory-resident and swapped-out states under three distinct OS schedulers. Newly admitted programs enter the **New** job pool until the **Long-Term Scheduler** loads them into the **Ready** queue, controlling the degree of multiprogramming. The **Short-Term Scheduler** dispatches processes between **Ready** and **Running**, while **Waiting** holds processes blocked on I/O; when RAM pressure rises, the **Medium-Term Scheduler** swaps processes out to **Suspended Ready** or **Suspended Blocked** on disk before completion leads to **Terminated**.

- **Threads (Lightweight Processes)**: All threads within a process **share** the **Code (Text), Data, Heap, and Open Files**, while each thread maintains its **own Stack, Registers, Program Counter, and Thread ID**.
  - **User-Level Threads (ULT)**: Managed in user space (`O(1)` fast switch, no kernel support needed, but one blocking system call blocks the entire process; cannot exploit multiple CPU cores).
  - **Kernel-Level Threads (KLT)**: Managed by OS kernel (true multi-core parallelism; slower mode-switch overhead).

### 2. CPU Scheduling Algorithms & Numericals

#### Key Scheduling Formulas
$$\text{Turnaround Time (TAT)} = \text{Completion Time (CT)} - \text{Arrival Time (AT)}$$
$$\text{Waiting Time (WT)} = \text{TAT} - \text{Burst Time (BT)}$$
$$\text{Response Time (RT)} = \text{First CPU Allocation Time} - \text{AT}$$

| Algorithm | Preemptive? | Criterion | Starvation Possible? | Key Exam Properties |
|---|---|---|---|---|
| **FCFS** | No | Earliest Arrival Time | No | Suffers **Convoy Effect** (short processes stuck behind one long CPU-bound job) |
| **SJF** | No | Shortest Burst Time | **Yes** | Provably **minimum average waiting time** among non-preemptive algorithms |
| **SRTF** | **Yes** | Shortest Remaining Burst | **Yes** | Preemptive SJF; provably minimum average WT overall; higher context-switch count |
| **Round Robin (RR)** | **Yes** | Fixed Time Quantum $q$ | No | Fair response time; if $q \to \infty$, reduces to FCFS; if $q$ too small, context-switch overhead dominates |
| **Priority** | Either | Highest Priority | **Yes** (low priority) | Solved by **Aging** (gradually raising priority of long-waiting processes) |

**Worked Exam Numerical (SJF Non-Preemptive)**: Given `P1=5, P2=3, P3=6, P4=1` arriving at $t=0$:
Execution order by shortest burst: `P4(1) -> P2(3) -> P1(5) -> P3(6)`.
- `P4`: CT = 1, TAT = 1, WT = 0
- `P2`: CT = 4, TAT = 4, WT = 1
- `P1`: CT = 9, TAT = 9, WT = 4
- `P3`: CT = 15, TAT = 15, WT = 9
Average TAT $= (1+4+9+15)/4 = \mathbf{7.25\text{ ms}}$; Average WT $= (0+1+4+9)/4 = \mathbf{3.50\text{ ms}}$.

### 3. Process Synchronization & Deadlocks

A **Race Condition** occurs when outcome depends on the non-deterministic execution order of concurrent threads accessing shared state. Any **Critical Section** solution must satisfy three conditions:
1. **Mutual Exclusion**: At most one process executes in its critical section at any time.
2. **Progress**: If no process is in the critical section and some wish to enter, only processes not in their remainder section may decide who enters next, and selection cannot be postponed indefinitely.
3. **Bounded Waiting**: There is a finite upper bound on how many times other processes may enter after a process requests entry (prevents starvation).

- **Peterson's Algorithm**: Software mutual-exclusion solution for **2 processes** using shared `flag[2]` and `turn` (assumes sequential memory consistency; modern CPUs require memory barriers).
- **Semaphores**: Integer variable $S$ accessed solely via atomic **`wait(S)` (`P`)** and **`signal(S)` (`V`)**:
  - **Binary Semaphore** (`0` or `1`): Used for mutual exclusion or signaling.
  - **Counting Semaphore**: Ranges over unrestricted integers to guard $N$ identical resource instances.
  - **Mutex vs Binary Semaphore**: A **Mutex** has **ownership** (only the thread that locked it can unlock it and supports priority inheritance), whereas any thread/ISR can `signal()` a binary semaphore.
- **Classical Synchronization Problems**:
  - **Producer-Consumer (Bounded Buffer)**: Uses 3 semaphores: `mutex = 1`, `empty = n`, `full = 0`. *(Order trap: producer must execute `wait(empty)` BEFORE `wait(mutex)`, otherwise deadlock occurs when buffer is full!)*
  - **Dining Philosophers**: Deadlock happens if all 5 pick up their left chopstick simultaneously; break circular wait by allowing at most $N-1$ philosophers at the table or making one philosopher pick right-before-left.

#### Deadlocks (Coffman Conditions & Banker's Algorithm)

All **four Coffman conditions** must hold simultaneously for a deadlock to occur:
1. **Mutual Exclusion** (non-shareable resources)
2. **Hold and Wait** (holding $\ge 1$ resource while waiting for more)
3. **No Preemption** (resources released only voluntarily)
4. **Circular Wait** ($P_0 \to P_1 \to \dots \to P_n \to P_0$)

| Deadlock Handling Strategy | How It Works | Exam Distinction |
|---|---|---|
| **Prevention** | Design system so at least **one Coffman condition cannot hold** (e.g., request all resources upfront breaks Hold & Wait; total resource ordering breaks Circular Wait) | Low device utilization; prevents deadlock structurally |
| **Avoidance** | Inspect future max needs before granting requests (**Resource Allocation Graph** for single-instance; **Banker's Algorithm** for multi-instance) | **RAG cycle**: necessary & sufficient for single-instance deadlock; **necessary but NOT sufficient** when multi-instance resources exist |
| **Detection & Recovery** | Allow deadlocks, run periodic cycle/matrix check (Wait-For Graph), then terminate processes or preempt resources | Higher throughput when deadlocks are rare |
| **Ignorance (Ostrich)** | Assume deadlocks rarely happen and let user/OS reboot if frozen | Used by Linux, Windows, macOS for general applications |

**Banker's Algorithm Formula**:
1. Compute $\text{Need}[i][j] = \text{Max}[i][j] - \text{Allocation}[i][j]$.
2. Initialize $\text{Work} = \text{Available}$, $\text{Finish}[i] = \text{false}$.
3. Repeatedly pick process $i$ with $\text{Finish}[i] = \text{false}$ and $\text{Need}[i] \le \text{Work}$, then set $\text{Work} = \text{Work} + \text{Allocation}[i]$ and $\text{Finish}[i] = \text{true}$.
4. If all $\text{Finish}[i] = \text{true}$, the state is **Safe** (deadlock impossible along that safe sequence); otherwise **Unsafe** (deadlock *possible*, not guaranteed unless 0 safe sequences prevent completion of needed work).

### 4. Memory Management & Virtual Memory

- **Address Binding**: Compile-time (absolute code), Load-time (relocatable), Execution-time (requires hardware MMU — Relocation + Limit registers).
- **Fragmentation Comparison**:
  - **Contiguous Memory Allocation** (variable partitions): Suffers **External Fragmentation** (total free RAM suffices, but is split into non-contiguous holes). Mitigated by **Compaction**. Fixed partitions suffer **Internal Fragmentation** (unused space *inside* an allocated partition).
  - **First Fit** (fast, allocates first big-enough hole), **Best Fit** (smallest sufficient hole — leaves tiny unusable fragments), **Worst Fit** (largest hole), **Next Fit** (circular scan).
  - **Paging**: Physical RAM divided into fixed **Frames**; logical space divided into equal-sized **Pages** ($2^d$ bytes). Eliminates **external fragmentation** completely; leaves slight **internal fragmentation** (average $\frac{1}{2}$ page per process on the last page).
  - **Segmentation**: Variable-size logical segments (Code, Stack, Heap). Matches programmer view and protection, but suffers **external fragmentation**. **Segmented Paging** removes external fragmentation.

```mermaid
flowchart TD
  CPU["CPU Logical Address (p, d)"] --> TLB{"TLB Lookup"}
  TLB -->|"TLB Hit"| PA["Physical Address (f, d)"]
  TLB -->|"TLB Miss"| PT["Page Table in RAM"]
  PT -->|"Valid Bit = 1"| UPD["Update TLB + Form (f, d)"]
  UPD --> PA
  PT -->|"Valid Bit = 0"| PF["Page Fault Trap to OS"]
  PF -->|"Load Page from Disk"| PT
```

The virtual address translation diagram traces how the Memory Management Unit (MMU) splits a CPU-generated address into page number $p$ and offset $d$. On a **TLB Hit**, the frame number $f$ combines directly with $d$ to access physical RAM; on a **TLB Miss**, the hardware consults the in-memory **Page Table** (adding an extra memory access). If the page table's valid-invalid bit is `0`, a **Page Fault** traps to the OS kernel to bring the missing page from backing disk storage before restarting the instruction.

#### Key Virtual Memory & TLB Formulas

1. **Address Sizing**: Logical address space $2^m$ bytes with page size $2^d$ bytes $\implies d$ offset bits, $p = m - d$ page bits, and $2^p$ page-table entries.
2. **Effective Access Time (EAT) with TLB** (single-level paging):
   $$\text{EAT} = h \cdot (t_{\text{TLB}} + t_{\text{mem}}) + (1 - h) \cdot (t_{\text{TLB}} + 2 \cdot t_{\text{mem}})$$
   where $h$ is TLB hit ratio, $t_{\text{TLB}}$ is TLB lookup time, and $t_{\text{mem}}$ is RAM access time. *(With $k$-level paging, a TLB miss takes $(k+1) \cdot t_{\text{mem}}$).*
3. **Effective Access Time (EAT) with Page Fault Rate $p$**:
   $$\text{EAT} = (1 - p) \cdot t_{\text{mem}} + p \cdot t_{\text{page\_fault}}$$

#### Page Replacement, Dirty Bit & Thrashing

- **Dirty (Modified) Bit**: Set by hardware whenever a page in RAM is written to. On eviction, clean pages (`dirty=0`) are simply overwritten (no disk write needed), cutting page-fault I/O overhead in half.
- **Page Replacement Algorithms**:
  - **FIFO**: Evicts oldest loaded page. Simple, but suffers **Belady's Anomaly** (allocating *more* frames can paradoxically cause *more* page faults, e.g., reference string `1,2,3,4,1,2,5,1,2,3,4,5` with 3 vs 4 frames!).
  - **Optimal (Belady's MIN)**: Evicts page unused for longest future duration. Theoretical minimum faults; impossible to implement online. Never suffers Belady's anomaly.
  - **LRU (Least Recently Used)**: Evicts page unused for longest past duration. **Stack algorithm** — never suffers Belady's anomaly; approximated in hardware by **Second-Chance (Clock)** using a Reference bit.
- **Thrashing**: Occurs when degree of multiprogramming is too high ($\sum \text{Working Sets} > \text{Physical Frames}$), causing the CPU to spend nearly all time swapping pages rather than executing instructions, collapsing CPU utilization. Mitigated via **Working-Set Model** or **Page-Fault Frequency (PFF)** admission control.

### 5. Disk Scheduling, File Systems & Linux/UNIX Commands

**Disk Access Time** $= \text{Seek Time} + \text{Average Rotational Latency } (\frac{1}{2} \times \frac{60}{\text{RPM}}\text{ s}) + \text{Transfer Time}$.

| Disk Scheduling | Movement Rule | Starvation? | Exam Trap |
|---|---|---|---|
| **FCFS** | Services queue strictly in arrival order | No | High seek swing; sum $|\text{next} - \text{curr}|$ step-by-step |
| **SSTF** | Picks closest cylinder to current head | **Yes** | Greedy; may starve extreme inner/outer tracks |
| **SCAN (Elevator)** | Sweeps to **disk end** (0 or max cylinder), reverses | No | Must include travel to boundary (`0` or `max_cyl`) in total movement |
| **C-SCAN** | Sweeps one way to disk end, jumps back to `0` without servicing on return | No | Uniform wait time; check whether jump distance counts as head movement |
| **LOOK / C-LOOK** | Like SCAN/C-SCAN, but reverses at **last pending request** instead of physical boundary | No | Never hits `0` or `max_cyl` unless requested |

**File Allocation & Inodes**:
- **Contiguous**: Best sequential & direct access; suffers external fragmentation and file-growth limits.
- **Linked (FAT)**: No external fragmentation; poor random access (pointer chasing).
- **Indexed (UNIX Inode)**: Inode holds file metadata (permissions, size, timestamps, link count — **NOT the filename**, which lives in the directory entry!) plus e.g. 12 Direct pointers, 1 Single Indirect, 1 Double Indirect, and 1 Triple Indirect pointer.
  *Max File Size with block size $B$ and pointer size $P$* ($k = B/P$ pointers per block):
  $$\text{Max Size} = \left(N_{\text{direct}} + k + k^2 + k^3\right) \times B$$
- **File Systems & Partitioning**: Windows uses **MBR** (up to 2 TB, 4 primary partitions) or **GPT** (UEFI, >2 TB, 128 partitions) with **NTFS / FAT32 / exFAT / ReFS**; Linux commonly uses **ext4 / XFS / Btrfs**.

#### Essential Linux / UNIX Commands & Scripting Reference

| Command / Construct | Purpose & Critical Flags | Exam Trap / Output Behavior |
|---|---|---|
| `pwd` | Print Working Directory | Displays absolute path of current directory |
| `ls` | List directory contents (`-l` long details, `-a` hidden `.files`, `-t` sort by **modification time newest first**, `-r` reverse, `-S` sort by size) | `ls -ltr` lists oldest first, newest at the bottom! |
| `chmod` | Change file permissions (`u/g/o/a`, `+/-/=`, or octal `r=4, w=2, x=1`) | `chmod 755 file` $\to$ `rwxr-xr-x`; `chmod 644 file` $\to$ `rw-r--r--`; Sticky bit `1777` (on `/tmp`) prevents non-owners from deleting others' files; SUID `4755` runs with owner privileges |
| `chown` | Change owner/group (`chown user:group file`) | Only root/privileged user can give away ownership |
| `du` vs `df` | **`du -sh dir`**: disk space used by files/directories; **`df -h`**: free/used space on mounted filesystems | Common mix-up: `du` = file/dir usage, `df` = filesystem/partition free space |
| `ps` / `top` / `kill` | Inspect processes and send signals (`kill -9 PID` = `SIGKILL`; `kill -15 PID` = `SIGTERM`) | `SIGKILL (9)` and `SIGSTOP (19)` **cannot be caught or ignored**; `SIGTERM (15)` requests graceful shutdown |
| `uname` | System kernel info (`uname` = kernel name e.g. `Linux`, `-r` kernel release, **`-v` kernel version**, `-a` all) | IBPS SO IT 2022 asked both `uname` (kernel name) and `uname -v` (kernel version) |
| `grep` | Pattern search in text (`-i` ignore case, `-v` invert match, `-c` count lines, `-n` line numbers, `-r` recursive, `-E` extended regex) | Regex anchors: `^` start of line, `$` end of line |
| `sed` | Stream editor (`sed 's/old/new/g' file`, `-i` in-place edit) | Without `g`, replaces only the **first** match per line |
| `awk` | Field-based text processing (`awk -F':' '{print $1, $NF}' /etc/passwd`) | `$0` = whole line, `$1` = 1st field, `$NF` = last field, `NR` = current line number |
| `nmap` / `tcpdump` | `nmap`: network port scanner/auditor; `tcpdump`: CLI packet sniffer | Covered further in [[Information Security and Cryptography]] |
| **Bash Special Vars** | **`$?`** = exit status of **last executed command** (`0` = success); `$$` = current shell PID; `$!` = last background job PID; `$#` = arg count; `$@` = all positional args | Standard Bash `for` loop: `for i in 1 2 3; do echo $i; done` (`$(cmd)` for command substitution) |

## Mnemonics

- **4 Coffman Deadlock Conditions (M-H-N-C)**: **M**any **H**old **N**o **C**ycles $\to$ **M**utual Exclusion, **H**old & Wait, **N**o Preemption, **C**ircular Wait.
- **Permission Bits (`rwx`)**: **R**ead = **4**, **W**rite = **2**, e**X**ecute = **1** (powers of 2: $2^2, 2^1, 2^0$). Standard `umask 022` subtracts from `777` (dirs `755`) and `666` (files `644`).
- **Bash `$` Variables**: **`$?`** asks *"Did it succeed?"* (exit status); **`$$`** looks like two `S`s = **S**hell PID; **`$#`** `#` means **number** of arguments; **`$!`** bang = background job PID.
- **Belady's Anomaly**: **F**IFO **F**ails (**F**aults increase with **F**rames); **O**ptimal and **L**RU are **O**K (stack algorithms).
- **Scheduling Optimalities**: **SJF/SRTF** minimizes average Waiting Time; **RR** optimizes Response Time; **Priority** causes starvation (fixed by **Aging**).

## Related notes

- [[Data Communication and Computer Networks]]
- [[Computer Organization and Compiler Design]]
- [[Information Security and Cryptography]]
- [[Data Structures and Algorithms]]
- [[Computer Fundamentals Hardware and Memory]]
- [[Operating Systems Extensions and Shortcuts]]
- [[Software Engineering and Testing]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (IBPS SO IT Mains 2025, 09 Nov 2025 — `IBPS_SO_IT_Mains_2025_Adda.pdf` Q5, Q7, Q53, Q54; hub: https://www.bankersadda.com/ibps-so-previous-year-question-paper/)**:
  - Q5: *"Three processes P1, P2, and P3 arrive at time 0 with burst times of 6, 2, and 4 units respectively. Using Non-Preemptive SJF Scheduling, what is the Turnaround Time (TAT) for P3?"* $\to$ **Answer: (c) 6 units** (`P2(2)` finishes at 2, then `P3(4)` finishes at `2 + 4 = 6`).
  - Q7: *"External fragmentation is commonly associated with which memory allocation technique?"* $\to$ **Answer: (a) Contiguous memory allocation**.
  - Q53: *"Which Linux command is used to display the current working directory?"* $\to$ **Answer: (c) `pwd`**.
  - Q54: *"In Linux, which symbol or command is used to check the exit status of the last executed command?"* $\to$ **Answer: (d) `$?`**.
- **PYQ (IBPS SO IT Mains 2024, 14 Dec 2024 — `IBPS_SO_IT_Mains_2024_Adda.pdf` Q6, Q7, Q18)**:
  - Q6: *"Which Linux command option is commonly used with ls to display files sorted by their last modified time?"* $\to$ **Answer: (d) `ls -t`**.
  - Q7: *"Which of the following is NOT a valid file system format used in operating systems?"* $\to$ **Answer: (d) `FAT84`**.
  - Q18: Valid Bash `for` loop syntax $\to$ **`for i in 1 2 3 4 5; do echo $i; done`** **Answer: (b)**.
- **PYQ (IBPS SO IT Mains 2023 — `IBPS_SO_IT_Mains_2023_Adda.pdf` Q5, Q14, Q44)**:
  - Q5: `fork()` returns **`0` to child, positive child PID to parent, negative on failure** **Answer: (d)**.
  - Q14: Disk space usage of files and directories $\to$ **`du`** **Answer: (c)**.
  - Q44: More time swapping pages than executing $\to$ **Thrashing** **Answer: (b)**.
- **PYQ (IBPS SO IT Mains 2022 — `IBPS_SO_IT_Mains_2022_Adda.pdf` Q7, Q38, Q54)**:
  - Q7: Banker's Algorithm with Allocation `P1(0,1,0), P2(2,0,0), P3(3,0,2), P4(2,1,1)`, Max `P1(7,5,3), P2(3,2,2), P3(9,0,2), P4(2,2,2)`, Available `(3,2,1)` $\to$ **Number of safe sequences = `0`** (P1 needs 4 units of R2, but total R2 across all processes + available is only $1+1+2=4$, leaving max `3` after others finish).
  - Q38: FCFS disk queue `95, 180, 34, 119, 11, 123, 62, 64` starting at head `50` $\to$ **Total head movement = `644`** ($45+85+146+85+108+112+61+2$).
  - Q54: **Dirty bit** identifies pages modified in memory not yet written to disk.
- **Expected (inspired by https://www.oliveboard.in/ibps-rrb-it-officer-syllabus/ & https://thevictorykey.com/rrb-so-it/professional-knowledge-questions)**:
  *Q: A paging system has TLB hit ratio 80%, TLB access time 20 ns, and main memory access time 100 ns. What is the Effective Access Time (EAT)?*
  (a) 120 ns (b) 140 ns (c) 150 ns (d) 160 ns (e) 220 ns.
  **Answer: (b) 140 ns**. $\text{EAT} = 0.8(20 + 100) + 0.2(20 + 200) = 96 + 44 = 140\text{ ns}$.
- **Expected (inspired by https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus)**:
  *Q: Executing `chmod 750 deploy.sh` grants which permissions to the group and others respectively?*
  (a) Read-only to group, none to others (b) Read and execute to group, none to others (c) Read and write to group, execute to others (d) Full permissions to group, read-only to others (e) Read and execute to both group and others.
  **Answer: (b)**. `7 (rwx)` for owner, `5 (4+1 = r-x)` for group, `0 (---)` for others.

> [!summary] Quick revision
> - **`fork()`**: Returns `0` in child, child PID (`>0`) in parent, `-1` on error; $n$ sequential forks $\to 2^n - 1$ new children.
> - **Scheduling**: $\text{TAT} = \text{CT} - \text{AT}$; $\text{WT} = \text{TAT} - \text{BT}$. SJF minimizes avg WT; Aging fixes Priority starvation; FCFS causes Convoy effect.
> - **Deadlocks**: 4 Coffman conditions (Mutual Exclusion, Hold & Wait, No Preemption, Circular Wait). Banker's checks $\text{Need} = \text{Max} - \text{Allocation} \le \text{Work}$.
> - **Fragmentation**: Contiguous allocation & Segmentation $\implies$ **External** fragmentation; Paging $\implies$ **Internal** fragmentation only.
> - **Virtual Memory**: $\text{EAT}_{\text{TLB}} = h(t_{\text{TLB}} + t_{\text{mem}}) + (1-h)(t_{\text{TLB}} + 2t_{\text{mem}})$. **FIFO** suffers **Belady's Anomaly**; **LRU** and **Optimal** do not. **Dirty bit** avoids rewriting clean evicted pages.
> - **Disk**: SCAN goes to physical disk boundary (`0` / `max`); LOOK stops at last request.
> - **Linux CLI**: `pwd` (working dir), `ls -t` (newest modified first), `chmod` (`r=4,w=2,x=1`), `du` (dir usage) vs `df` (filesystem free), `uname -v` (kernel version), `$?` (last exit status), `awk -F:` (field extraction).
