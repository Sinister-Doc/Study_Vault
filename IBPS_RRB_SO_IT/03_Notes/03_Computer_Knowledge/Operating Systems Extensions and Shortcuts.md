---
title: Operating Systems Extensions and Shortcuts
syllabus_refs: [P1-5.3]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources: [https://www.ibps.in/wp-content/uploads/CRP-RRBs-XV-notification_Revised.pdf, https://www.bankersadda.com/wp-content/uploads/multisite/2025/12/09183310/IBPS-RRB-Computer-Capsule-2025-PO-and-Clerk.pdf, https://www.adda247.com/jobs/ibps-rrb-previous-year-question-paper/, https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/, https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus]
priority: high
---

# Operating Systems Extensions and Shortcuts

> [!exam-focus]
> **How this topic is tested**: Operating Systems, File Extensions, MS-DOS/Linux commands, and Windows/Browser Shortcuts contribute roughly **6–8 questions out of 40** in Computer Knowledge (*estimate, derived from 2023–2025 IBPS RRB PO/Clerk Mains PYQs and Scale-II booklets*). Expect fast identification questions: distinguishing an OS from programming languages (`Python` is NOT an OS), UNIX origins (**Bell Labs**) & **Shell** interface, **Windows File Explorer view modes**, identifying valid `.docx`/`.xlsx`/`.pptx`/`.exe`/`.zip` extensions, and matching universal Windows/browser keyboard shortcuts (`Win+L`, `Win+D`, `Ctrl+Shift+Esc`, `Ctrl+L`, `Ctrl+Shift+T`).

## Core explanation

### 1. Software Categories and Core OS Functions

Software divides into three major categories:
1. **System Software**: Directly manages hardware and provides the runtime foundation for applications (e.g., **Operating Systems**, Device Drivers, Firmware, Language Translators).
2. **Utility Software**: Analyzes, optimizes, protects, or maintains the system (e.g., **Disk Defragmenter**, Disk Cleanup, Antivirus, Backup utilities, File Compression tools).
3. **Application Software**: Solves end-user productivity or business tasks (e.g., MS Office, Web Browsers, Tally, VLC Media Player).

An **Operating System (OS)** performs six essential management roles: **Process Management** (CPU scheduling, context switching, deadlock handling), **Memory Management** (RAM allocation, **Virtual Memory** extending RAM via disk swap space), **File Management** (directories, permissions, file systems like **NTFS**, `exFAT`, `ext4`, `APFS`), **Device / I/O Management** (drivers, **Spooling** print jobs to a disk buffer), **Security & Protection**, and **Command Interpretation** via the **Shell** (the interface between the user and the OS **Kernel**).

### 2. OS Types and Major Platforms

| OS Type | Key Mechanism | Ideal Use Case / Examples |
|---|---|---|
| **Batch OS** | Groups similar non-interactive jobs into batches | Legacy payroll, bulk EOD bank ledger runs |
| **Multiprogramming** | Keeps multiple jobs in RAM so CPU never idles during I/O wait | General server throughput |
| **Time-Sharing / Multitasking** | Allocates rapid CPU time slices across interactive users/tasks | **UNIX**, Linux, Windows, macOS |
| **Multiprocessing** | Coordinates 2+ physical CPUs/cores in one system | High-throughput enterprise servers |
| **Real-Time OS (RTOS)** | Guarantees deterministic response within **strict deadlines** | ATMs, aircraft avionics, medical ICU (**VxWorks**, QNX) |
| **Distributed OS** | Presents multiple networked computers as a single unified system | Clustered cloud computing |
| **Embedded / Mobile OS** | Purpose-built for appliances and phones | **Android** (**Linux kernel**), **iOS** (**Darwin kernel**) |

- **UNIX**: Influential multi-user, time-sharing OS developed at **Bell Labs** (Ken Thompson & Dennis Ritchie, 1969).
- **Linux**: Open-source Unix-like **kernel** created by **Linus Torvalds (1991)** (distributions: Ubuntu, RHEL, Fedora, Debian).
- **Microsoft Windows**: Uses the Windows NT kernel, **NTFS** (default modern file system; also supports `FAT32` and `exFAT` for flash drives), **MBR/GPT** partition styles, and **Windows Server** for enterprise networks.
  - **Windows Power States**: **Sleep / Standby** keeps session state in low-power RAM for instant resume; **Hibernate** saves RAM contents to disk (`hiberfil.sys`) and powers off completely.
  - **Windows File Explorer View Modes**: **Icons** (Extra Large, Large, Medium, Small), **List**, **Details**, **Tiles**, and **Content** (tested in RRB PO Mains 2025!).

```mermaid
flowchart TD
  USR["User / End-User Apps (Word, Browser)"] --> SHL["Shell (GUI Explorer or CLI CMD / Bash)"]
  SHL --> SYS["System Calls and APIs"]
  SYS --> KRN["OS Kernel (Process, Memory, File, I/O)"]
  KRN --> DRV["Device Drivers and Hardware"]
```

The layered diagram illustrates how user requests cross the OS boundary. Applications and users interact with the **Shell** (graphical desktop or command line), which translates commands through system calls into the **Kernel**—the privileged core managing CPU scheduling, RAM/virtual memory, NTFS/ext4 filesystems, and hardware drivers.

### 3. Essential MS-DOS / Windows CMD and Linux Commands

| Command (DOS / Windows CMD) | Function | Linux Equivalent |
|---|---|---|
| `DIR` | Lists files and subdirectories in current directory | `ls` (`ls -la`) |
| `CD <path>` / `CD ..` | Changes directory / moves up to parent directory | `cd <path>` / `cd ..` |
| `CLS` | Clears the command prompt screen | `clear` |
| `MD` / `MKDIR` & `RD` / `RMDIR` | Creates / deletes a directory | `mkdir` / `rmdir` |
| `COPY` / `XCOPY` | Copies files / copies directory trees | `cp` (`cp -r`) |
| `DEL` / `REN` | Deletes files / renames files | `rm` / `mv` |
| `TYPE <file>` | Displays contents of a text file | `cat <file>` |
| `CHKDSK` | Checks disk file system integrity and fixes errors | `fsck` |
| `PING <host>` | Tests IP reachability via ICMP Echo Request/Reply | `ping <host>` |
| `IPCONFIG` | Displays IP address, subnet mask, and default gateway (`ipconfig /all`) | `ip addr` / `ifconfig` |
| `TRACERT` / `NETSTAT` | Traces network hops / lists active ports & connections | `traceroute` / `ss` or `netstat` |
| `TASKLIST` / `TASKKILL` | Lists running processes / terminates process by PID/name | `ps` / `kill` |
| `VER` / `EXIT` | Shows Windows version / closes command shell | `uname -a` (`uname -r` kernel) / `exit` |

*(For deeper Linux commands like `chmod`, `chown`, `grep`, `sed`, `awk`, `pwd`, `$?`, see [[Operating Systems and Linux]].)*

### 4. High-Yield File Extensions Reference

| Category | Extension | File Type / Application | Exam Note |
|---|---|---|---|
| **MS Office** | `.docx` / `.doc` | MS Word Document (`2007+` XML vs `97–2003`) | `.dotx` = Word Template |
| **MS Office** | `.xlsx` / `.xls` | MS Excel Workbook (`2007+` XML vs `97–2003`) | `.xlsm` = Macro-Enabled; `.csv` = Comma-Separated Values |
| **MS Office** | `.pptx` / `.ppt` | MS PowerPoint Presentation (`2007+` vs legacy) | `.ppsx` = PowerPoint Show |
| **MS Office** | `.accdb` / `.mdb` | MS Access Database (`2007+` vs legacy) | Desktop RDBMS |
| **Documents** | `.pdf` / `.txt` / `.rtf` | Portable Document Format / Plain Text / Rich Text | `.pdf` preserves cross-platform layout |
| **System / Exec** | `.exe` | Windows Executable Program | Directly launched by OS loader |
| **System / Exec** | `.bat` / `.msi` | Windows Batch Script / Microsoft Installer | Plaintext CLI script vs install package |
| **System / Exec** | `.sys` / `.dll` | System Configuration/Driver / Dynamic Link Library | Shared runtime libraries |
| **Archives** | `.zip` / `.rar` / `.iso` | Compressed Archives / Optical Disc Image | Lossless archive vs bootable image |
| **Web / Code** | `.html` / `.css` / `.js` | Webpage Structure / Styling / Client Script | `.json` & `.xml` for data interchange |
| **Images** | `.jpg` / `.png` / `.gif` / `.bmp` | Lossy photo / Lossless transparency / Animated 256-color / Uncompressed bitmap | `.svg` = scalable XML vector |
| **Media** | `.mp3` / `.wav` / `.mp4` | Compressed audio / Uncompressed audio / MPEG-4 video | `.avi`, `.mkv` video containers |

### 5. Windows, Universal Function Keys, and Browser Shortcuts

#### Windows OS & File Explorer Shortcuts

| Shortcut | Action |
|---|---|
| **`Win + L`** | **Lock** the Windows PC immediately (returns to sign-in screen) |
| **`Win + D`** | Show / hide the **Desktop** (minimizes/restores all open windows) |
| **`Win + E`** | Open **File Explorer** |
| **`Win + R`** | Open the **Run** dialog box |
| **`Win + I`** | Open Windows **Settings** |
| **`Win + P`** | Open display **Projection** options (Extend / Duplicate) |
| **`Alt + Tab`** | Switch between open applications |
| **`Alt + F4`** | Close the active application window (or Shut Down on Desktop) |
| **`Ctrl + Shift + Esc`** | Open **Task Manager** directly (vs `Ctrl+Alt+Del` security options screen) |
| **`Shift + Delete`** | **Permanently delete** selected file bypassing Recycle Bin |

#### Universal Function Keys (`F1–F12`) and Browser Shortcuts

| Key / Shortcut | Action in Windows / Apps / Browsers |
|---|---|
| **`F1`** | Open **Help** in almost all applications |
| **`F2`** | **Rename** selected file/folder (in Excel: edit active cell) |
| **`F3`** | Search for files or text |
| **`F5`** | **Refresh** active window / webpage (`Ctrl+F5` = Hard refresh bypassing cache) |
| **`F11`** | Toggle **Full-Screen** mode in browsers & File Explorer |
| **`Ctrl + L`** / `Alt + D` / `F6` | Jump cursor directly to the **Web Browser Address Bar** |
| **`Ctrl + T`** / **`Ctrl + W`** | Open a **New Tab** / Close current tab |
| **`Ctrl + Shift + T`** | **Reopen the most recently closed browser tab** |
| **`Ctrl + Shift + N`** | Open **Incognito / InPrivate** window (Chrome/Edge; `Ctrl+Shift+P` in Firefox) |
| **`Ctrl + H`** / **`Ctrl + J`** | Open Browser **History** / **Downloads** |
| **`Ctrl + D`** | **Bookmark** current webpage |

## Mnemonics

- **`Win + L-D-E-R`**: **L**ock (`Win+L`), **D**esktop (`Win+D`), **E**xplorer (`Win+E`), **R**un (`Win+R`).
- **Browser Tab Trio**: `Ctrl+T` = **T**ab new, `Ctrl+W` = **W**ipe/close tab, `Ctrl+Shift+T` = **T**ime-travel back to closed tab.
- **`Ctrl + L` = Location**: Jumps straight to the URL **L**ocation bar in any browser.
- **Function Trio `F1-F2-F5`**: `F1` = **H**elp (1st key), `F2` = **R**ename (2 names), `F5` = **R**efresh.

## Related notes

- [[Operating Systems and Linux]]
- [[Computer Fundamentals Hardware and Memory]]
- [[MS Office Suite Word Excel PowerPoint]]
- [[Networking Internet Ports and Cyber Hygiene]]
- [[Number Systems Logic and Abbreviations]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (`2025`, IBPS RRB PO Mains, Dec 28, 2025, Q11, Q17, Q24, Q38 / Adda247 2025 PDF)**: Which is NOT an operating system (`Python`); multi-user time-sharing OS developed at Bell Labs (`UNIX`); UNIX program acting as interface between user and kernel (`Shell`); valid group of Windows File Explorer View modes (`Icons, Tiles, List, Details`). Source: [IBPS RRB PYQs](https://www.adda247.com/jobs/ibps-rrb-previous-year-question-paper/).
- **PYQ (`2025`, IBPS RRB Clerk Mains, Q2, Q3, Q4, Q25, Q26, Q30 / Adda247 2025 PDF)**: `.pptx` default application (`Microsoft PowerPoint`); key cancelling/aborting current operation (`Esc`); key advancing cursor to next tab stop (`Tab`); shortcut jumping to browser address bar (`Ctrl + L`); definition of System Software (`directly controls and manages computer hardware`). Source: [IBPS RRB PYQs](https://www.adda247.com/jobs/ibps-rrb-previous-year-question-paper/).
- **PYQ (`2023`, IBPS RRB PO/Clerk, Capsule Q5 & Q8)**: Universal Help function key (`F1`); software category of Disk Defragmenter (`Utility Software`). Source: [Adda Computer Capsule 2025](https://www.bankersadda.com/wp-content/uploads/multisite/2025/12/09183310/IBPS-RRB-Computer-Capsule-2025-PO-and-Clerk.pdf).
- **PYQ (`ixamBee Scale-II Computer Booklet`, Q26–Q34, Q97–Q98)**: Linux kernel creator (`Linus Torvalds`); Android underlying kernel (`Linux kernel`); OS responding within guaranteed deadline (`Real-time operating system`); Windows lock shortcut (`Win + L`); executable & archive extensions (`.exe`, `.zip`). Source: [ixamBee Scale-II Hub](https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus).
- **Expected (`P1-5.3`, source: https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/)**: Distinguish `Shift+Delete` (permanent delete) from `Delete` (Recycle Bin), `Ctrl+Shift+Esc` (direct Task Manager) from `Ctrl+Alt+Del`, and identify MS-DOS `CHKDSK` and `CLS`.

> [!summary] Quick revision
> - **UNIX** (Bell Labs) & **Linux** (Linus Torvalds, 1991); **Android** uses Linux kernel; **Shell** connects user to Kernel.
> - **RTOS** guarantees strict response deadlines; **Utility Software** includes Disk Defragmenter and Antivirus.
> - **DOS Commands**: `DIR` (list), `CLS` (clear), `CD` (change dir), `CHKDSK` (disk check), `IPCONFIG` (IP info), `PING` (reachability).
> - **Extensions**: `.docx` (Word), `.xlsx` (Excel), `.pptx` (PowerPoint), `.accdb` (Access), `.exe` (executable), `.bat` (batch), `.dll` (library), `.zip` (archive).
> - **Windows Shortcuts**: `Win+L` (Lock), `Win+D` (Desktop), `Win+E` (Explorer), `Win+R` (Run), `Ctrl+Shift+Esc` (Task Manager), `Shift+Del` (Permanent delete).
> - **Browser Shortcuts**: `Ctrl+L` (Address bar), `Ctrl+T` (New tab), `Ctrl+W` (Close tab), `Ctrl+Shift+T` (Reopen closed tab), `F5` (Refresh), `F11` (Full screen).
