---
title: Networking Internet Ports and Cyber Hygiene
syllabus_refs: [P1-5.5]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources: [https://www.ibps.in/wp-content/uploads/CRP-RRBs-XV-notification_Revised.pdf, https://www.bankersadda.com/wp-content/uploads/multisite/2025/12/09183310/IBPS-RRB-Computer-Capsule-2025-PO-and-Clerk.pdf, https://www.adda247.com/jobs/ibps-rrb-previous-year-question-paper/, https://www.bankersadda.com/ibps-rrb-officer-scale-2-exam-analysis-2025/, https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus]
priority: high
---

# Networking Internet Ports and Cyber Hygiene

> [!exam-focus]
> **How this topic is tested**: Internet, Networking Basics, Email/Web Ports, Basic DBMS, and Cyber Hygiene contribute roughly **9–11 questions out of 40** in Computer Knowledge (*estimate, derived from 2023–2025 IBPS RRB PO/Clerk Mains PYQs and Scale-II Computer booklets*). Recent 2025 exams heavily tested **IPv4 (`32-bit`) vs IPv6 (`128-bit` hexadecimal)**, **POP3 (Port `110`) vs IMAP (`143`) vs SMTP (`25`)**, **Hub vs Switch vs Router vs Modem**, **Malware classification (Worm vs Virus vs Trojan vs Ransomware vs Rootkit)**, **Phishing/Vishing/Smishing**, **Authentication vs Authorization**, and **URL / Bandwidth / Cookie** fundamentals.

## Core explanation

### 1. Network Types, Communication Modes, and Topologies

- **Network Types by Scope**:
  - **PAN (Personal Area Network)**: Short range (~10 m) via **Bluetooth**, **Infrared**, or Wireless USB (e.g., phone + headset).
  - **LAN (Local Area Network)**: Building or office via Ethernet (`IEEE 802.3`) or Wi-Fi (`IEEE 802.11`).
  - **CAN (Campus Area Network)**: Interconnected LANs across a university or corporate campus.
  - **MAN (Metropolitan Area Network)**: Spans a city or town (e.g., cable TV / metro fiber).
  - **WAN (Wide Area Network)**: Spans countries/continents connecting multiple LANs (the **Internet** is the largest public WAN; **ARPANET** adopted TCP/IP on **January 1, 1983**).
  - **SAN / VPN**: **SAN** (Storage Area Network) provides block-level enterprise storage access; **VPN** (Virtual Private Network) extends an encrypted private tunnel across a public network.
- **Data Transmission Modes**:
  - **Simplex**: Unidirectional only (Radio, TV broadcast, keyboard → CPU).
  - **Half-Duplex**: Bidirectional, **one at a time** (Walkie-Talkie).
  - **Full-Duplex**: Bidirectional **simultaneously** (Telephone call, modern switched Ethernet).

#### Six Network Topologies

| Topology | Physical Layout | Fault Tolerance | Cost & Cabling | Exam Key Fact |
|---|---|---|---|---|
| **Mesh** | Every node connects point-to-point to every other node | **Highest** (no single point of failure) | Highest ($n(n-1)/2$ full-mesh links) | Each node needs $(n-1)$ I/O ports |
| **Star** | All nodes connect to a **central Hub or Switch** | Moderate (single cable fault isolates 1 node; central hub = SPOF) | Moderate ($n$ cables) | Most common modern office LAN |
| **Bus** | Single shared backbone cable with terminators at both ends | Low (backbone break halts entire network) | Lowest | Uses coaxial cable + BNC T-connectors |
| **Ring** | Each node connects to exact **2 neighbors** in a closed loop | Low (unidirectional break disrupts loop unless dual ring) | Low | Uses **Token Passing** |
| **Tree** | Hierarchical root node branching to child hubs/switches | Moderate | Moderate | Combines Star + Bus backbone |
| **Hybrid** | Combines two or more topologies (e.g., Star-Ring, Star-Mesh) | High | High | Standard enterprise WAN/campus design |

### 2. OSI 7-Layer Model and Network Devices

The **OSI (Open Systems Interconnection)** reference model (developed by ISO) splits networking into **7 layers**, adding headers at each step (**Data Encapsulation**):

| Layer # | OSI Layer | PDU (Data Unit) | Core Responsibility | Typical Devices / Protocols |
|---|---|---|---|---|
| **7** | **Application** | Data | User-facing network services (Web, Email, File) | HTTP, HTTPS, FTP, SMTP, POP3, IMAP, DNS, **Gateway** |
| **6** | **Presentation** | Data | Encryption/Decryption, Compression, Format translation | SSL/TLS, JPEG, ASCII/UTF-8 |
| **5** | **Session** | Data | Dialog setup, maintenance, checkpoint sync | NetBIOS, RPC, SIP |
| **4** | **Transport** | **Segment** (TCP) / Datagram (UDP) | End-to-end delivery, ports, reliability & flow control | **TCP** (reliable), **UDP** (fast, connectionless) |
| **3** | **Network** | **Packet** | Logical addressing & best-path **routing** | **Router**, **IPv4/IPv6**, ICMP, ARP |
| **2** | **Data Link** | **Frame** | Physical **MAC** addressing & local error check | **Switch**, **Bridge**, **NIC** (48-bit MAC), PPP |
| **1** | **Physical** | **Bits** | Raw electrical/light/radio signal transmission | **Hub**, **Repeater**, **Modem**, Fiber/UTP cables |

- **Device Quick Distinguishers**:
  - **Repeater (L1)**: Boosts/regenerates weak signals to extend cable distance.
  - **Hub (L1)**: Central connector that blindly **broadcasts** incoming frames to ALL ports (no filtering).
  - **Modem**: **Mo**dulator-**Dem**odulator converting **digital ↔ analog** signals over telephone/cable lines.
  - **Bridge (L2)** vs **Switch (L2)**: Bridge connects two similar LAN segments using MAC addresses; Switch forwards frames intelligently to the exact destination MAC port.
  - **Router (L3)**: Connects different networks and selects optimal routes using **IP addresses**.
  - **Gateway (All / L7)**: Connects networks using completely **different protocols and architectures**.

### 3. Addressing (IPv4, IPv6, MAC), URLs, Email, and Well-Known Ports

- **IPv4 vs IPv6 vs MAC**:
  - **IPv4**: **32-bit** numeric address in dotted-decimal (`192.168.1.1`), organized into 5 classes: **Class A (`1–126`; `127.0.0.1` loopback)**, **Class B (`128–191`)**, **Class C (`192–223`)**, **Class D (`224–239` Multicast)**, **Class E (`240–255` Experimental/R&D)**.
  - **IPv6**: **128-bit** address represented in colon-separated **hexadecimal** (e.g., `2001:0db8::1`); eliminates NAT exhaustion and replaces broadcasts with Unicast/Multicast/Anycast.
  - **MAC Address**: **48-bit** (6 bytes, hexadecimal) permanent hardware address burned into the **NIC**.
- **Web Terminology**:
  - **URL (Uniform Resource Locator)**: Format `protocol://domain:port/path?query` — **Bandwidth** (maximum data transfer capacity per second) is **NOT** a URL component!
  - **Web Browser** (client software: Chrome, Mozilla Firefox, Edge, Safari) vs **Search Engine** (web index service: Google, Bing, DuckDuckGo).
  - **Cookie**: Small text file stored by a web server on a user's browser to remember session/preferences.
  - **VoIP**: Voice over IP platforms (Zoom, Skype, Google Meet).
- **Email Fundamentals**: First email sent by **Ray Tomlinson (1971)**; Hotmail co-founded by **Sabeer Bhatia (1996)**; address syntax `username@domain`. **`CC`** (Carbon Copy) shares recipients visibly; **`BCC`** (Blind Carbon Copy) **hides recipient addresses** from everyone else.

#### Must-Memorize Protocol Port Numbers

| Protocol | Port(s) | Core Role | Exam Trap / Distinction |
|---|---|---|---|
| **FTP** | **`20`** (Data), **`21`** (Control) | File Transfer Protocol | Uses two separate ports |
| **SSH** / **Telnet** | **`22`** / **`23`** | Remote terminal login | SSH is encrypted; Telnet is unencrypted plaintext |
| **SMTP** | **`25`** (TLS: `587`/`465`) | **Sending / relaying** outgoing email | Sends mail; NEVER downloads mail from inbox |
| **DNS** | **`53`** | Translates **domain names → IP addresses** | Internet's phonebook (UDP/TCP) |
| **DHCP** | **`67` / `68`** | Dynamically assigns IP addresses | Eliminates manual static IP config |
| **HTTP** / **HTTPS** | **`80`** / **`443`** | Web pages (`HTTPS` = HTTP + **SSL/TLS** padlock) | Developed originally by Tim Berners-Lee / Netscape (SSL) |
| **POP3** | **`110`** (SSL: `995`) | **Downloads** email to a **single device** | Typically deletes server copy after download |
| **IMAP** | **`143`** (SSL: `993`) | **Syncs** email folders & read state across **multiple devices** | Keeps emails stored on server |
| **SNMP** / **RDP** | `161` / `3389` | Network device monitoring / Remote Desktop | RDP (`3389`) commonly tested in SO IT |

```mermaid
flowchart LR
  USR["User Email / Browser"] -->|"Lookup IP (Port 53)"| DNS["DNS Server"]
  USR -->|"Browse (Port 443)"| WEB["HTTPS Web Server"]
  USR -->|"Send Mail (Port 25)"| SMTP["SMTP Server"]
  POP["POP3 Port 110 (1-Device Download)"] --> USR
  IMP["IMAP Port 143 (Multi-Device Sync)"] <--> USR
```

The protocol map separates name resolution, web access, and the three email protocols that IBPS examiners love to swap as distractors. Before a client connects to a server, DNS (`53`) resolves the hostname to an IP; HTTPS (`443`) secures web browsing; **SMTP (`25`) always pushes outgoing mail**, whereas **POP3 (`110`) pulls mail to a single offline device** and **IMAP (`143`) synchronizes folders across phones and laptops**.

### 4. DBMS Quick Basics and Cyber Hygiene

- **DBMS Core Terms (within `P1-5.5`)**: Table = **Relation**; Row = **Tuple / Record**; Column = **Attribute / Field**; Allowed values = **Domain**. **Primary Key** uniquely identifies every row (no duplicates, no `NULL`); **Foreign Key** links a child row to a parent Primary Key. **Normalization** eliminates data redundancy and insertion/update/deletion anomalies. Key SQL commands: `SELECT` (retrieve), `INSERT`, `UPDATE`, `DELETE`, `CREATE`.

#### Malware Taxonomy

| Malware Type | Replication / Delivery Mechanism | Primary Harm / Exam Keyword |
|---|---|---|
| **Virus** | Attaches to a **host file/program**; needs user execution | Corrupts/deletes files (e.g., Boot Sector, Macro, Direct Action / Non-resident virus) |
| **Worm** | **Standalone, self-replicating across networks** without host file | Consumes bandwidth and slows networks |
| **Trojan Horse** | **Disguises as legitimate software**; NOT self-replicating | Opens backdoors / steals data after user installs it |
| **Ransomware** | Phishing/exploit delivery | **Encrypts user files** and demands **ransom** payment |
| **Spyware & Keylogger** | Covert background installation | Secretly gathers data; **Keylogger** records **keystrokes** (passwords/PINs) |
| **Adware** | Bundled with freeware downloads | Displays unwanted pop-up ads |
| **Rootkit** | Deep OS/kernel compromise | **Hides malicious activity** and maintains privileged **root/admin** control |

#### Social Engineering, Network Attacks, and Cyber Hygiene

- **Phishing Variants**: **Phishing** (fraudulent emails/links imitating banks), **Vishing** (voice call scam), **Smishing** (SMS scam), **Whaling** (targets C-suite executives), **Pharming** (silently redirects traffic from real domain to fake website via DNS/hosts tampering).
- **Other Attacks**: **Spoofing** (impersonating trusted IP/MAC/email), **DoS / DDoS** (flooding a server with traffic so genuine users are denied service), **SQL Injection** (malicious SQL in unvalidated inputs), **Eavesdropping / Sniffing** (intercepting unencrypted traffic), **Shoulder Surfing** (peeking at PIN/screen physically), **Zombie / Botnet** (hijacked PC controlled remotely).
- **Security Controls & Indian Law**:
  - **Authentication** (verifying *who you are*: Password + OTP = **Two-Factor Authentication / 2FA**) vs **Authorization** (defining *what permissions you have*).
  - **Firewall**: Filters incoming/outgoing network traffic by security rules to block unauthorized access.
  - **Encryption**: Scrambles readable **plaintext** into unreadable **ciphertext** using keys (HTTPS shows TLS padlock).
  - **Digital Signature**: Ensures sender **authenticity, integrity, and non-repudiation**.
  - **CAPTCHA**: Distinguishes humans from automated bots; **Whitelisting** allows only approved sites/entities (vs Blacklisting).
  - **Information Technology (IT) Act, 2000**: India's primary statute governing cybercrime, electronic records, and digital signatures.
  - **Safe Online Banking Hygiene**: Never share **OTP, ATM PIN, CVV**, or passwords with anyone (even callers claiming to be bank staff); never click urgent KYC update links in SMS/email; verify HTTPS URL spelling (padlock / scheme); avoid saving cards or logging into net banking on public computers or open Wi-Fi.

## Mnemonics

- **OSI 7 Layers (Bottom→Top: "Please Do Not Throw Sausage Pizza Away")**: **P**hysical → **D**ata Link → **N**etwork → **T**ransport → **S**ession → **P**resentation → **A**pplication.
- **Email Trio**: **S**MTP = **S**ending (`25`); **P**OP3 = **P**ull & delete (`110`); **I**MAP = **I**n-sync everywhere (`143`).
- **Malware Three-Way**: **V**irus = needs host **V**essel; **W**orm = crawls **W**ires alone; **T**rojan = **T**ricky fake gift.
- **Phishing Channels**: **V**ishing = **V**oice; **S**mishing = **S**MS; **W**haling = big **W**hales (CEOs).

## Related notes

- [[Data Communication and Computer Networks]]
- [[Information Security and Cryptography]]
- [[DBMS and SQL Fundamentals]]
- [[Banking Technology and Emerging IT]]
- [[Operating Systems Extensions and Shortcuts]]
- [[Computer Fundamentals Hardware and Memory]]
- [[MS Office Suite Word Excel PowerPoint]]
- [[Number Systems Logic and Abbreviations]]
- [[Web Technologies and Server Stack]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (`2025`, IBPS RRB PO Mains, Dec 28, 2025, Q3, Q12, Q14, Q18, Q25, Q28, Q29, Q32, Q33, Q39 / Adda247 2025 PDF)**: POP3 primary role (`retrieving and downloading emails from server to client` on port `110`); scrambling data (`Encryption`); central LAN broadcasting connector (`Hub`); Layer 3 addressing/routing protocol (`IP`); PAN wireless tech (`Infrared`); non-URL component (`Bandwidth`); IPv6 format (`Hexadecimal`, 128-bit); self-replicating network malware (`Worm`); core VoIP group (`Skype, Zoom, Google Meet`); layered packet headers (`Data Encapsulation`). Source: [IBPS RRB PYQs](https://www.adda247.com/jobs/ibps-rrb-previous-year-question-paper/).
- **PYQ (`2025`, IBPS RRB Clerk Mains, Q11, Q13, Q15, Q16, Q22, Q34, Q37 / Adda247 2025 PDF)**: Verifying identity via credentials (`Authentication`); browser web addressing scheme (`URL`); traffic security filter (`Firewall`); malware disguised as genuine software (`Trojan`); small server-stored browser file (`Cookie`); max data transferred per unit time (`Bandwidth`); browser example (`Mozilla Firefox`). Source: [IBPS RRB PYQs](https://www.adda247.com/jobs/ibps-rrb-previous-year-question-paper/).
- **PYQ (`ixamBee Scale-II Computer Booklet`, Q47–Q78)**: Star topology central hub/switch; Router forwards packets via IP; IPv4 **`32` bits** vs IPv6 **`128` bits**; BCC hides recipients; Optical fiber carries light pulses; Tuple = row; Normalization reduces redundancy/anomalies; Vishing = voice phishing; 2FA = password + OTP; **IT Act 2000** covers cybercrime in India. Source: [ixamBee Scale-II Hub](https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus).
- **Expected (`P1-5.5`, source: https://www.bankersadda.com/wp-content/uploads/multisite/2025/12/09183310/IBPS-RRB-Computer-Capsule-2025-PO-and-Clerk.pdf)**: Calculate links needed for a 6-node full mesh topology ($6 \times 5 / 2 = 15$), identify the 48-bit addressing layer (`Data Link Layer / MAC`), and match port numbers `DNS 53`, `FTP 20/21`, `HTTPS 443`, `POP3 110`, `IMAP 143`.

> [!summary] Quick revision
> - **Network Topologies**: Full Mesh needs **$n(n-1)/2$** links; **Star** uses central Hub/Switch; **Ring** uses token passing; **Bus** uses shared backbone.
> - **Devices & OSI**: **Hub/Repeater** (L1); **Switch/Bridge/NIC (48-bit MAC)** (L2); **Router (IP)** (L3); **Gateway** (All layers); **Modem** converts Digital ↔ Analog.
> - **Addresses**: **IPv4 = 32 bits** (dotted decimal, Classes A–E; `127.0.0.1` loopback); **IPv6 = 128 bits** (hexadecimal); **MAC = 48 bits** (hex).
> - **Ports**: `FTP 20/21`, `SSH 22`, `Telnet 23`, **`SMTP 25`** (send), `DNS 53`, `DHCP 67/68`, `HTTP 80`, **`POP3 110`** (1-device pull), **`IMAP 143`** (multi-device sync), `HTTPS 443`.
> - **Malware**: **Virus** (needs host file), **Worm** (standalone self-replicating), **Trojan** (fake useful app), **Ransomware** (encrypts for ransom), **Rootkit** (hides admin access).
> - **Cyber Hygiene**: **Authentication** (who you are; Password+OTP = **2FA**) vs **Authorization** (permissions); **BCC** hides emails; **IT Act 2000**; never share **OTP/PIN/CVV**.
