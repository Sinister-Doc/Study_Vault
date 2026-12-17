---
title: Data Communication and Computer Networks
syllabus_refs: [P1-1.3]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources:
  - https://www.oliveboard.in/ibps-rrb-it-officer-syllabus/
  - https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus
  - https://thevictorykey.com/rrb-so-it/professional-knowledge-questions
  - https://www.bankersadda.com/ibps-so-previous-year-question-paper/
priority: high
---

# Data Communication and Computer Networks

> [!exam-focus]
> **Weightage & Trend**: Highest-yield or co-highest-yield unit alongside DBMS, contributing **8–12 questions** across Networking Protocols, IPv4/IPv6 Addressing & Subnetting, Switching/ARQ, Routing, Email Systems, and Application Ports (estimate derived from IBPS SO IT 2024–2025 & RRB SO IT 2016/2024 recall analyses; Adda247's 2025 SO IT breakdown reported ~7 Networking + 2 Email questions, excluding 3 Security questions).
> **Question Styles**: Protocol/port matching (`SMTP`, `POP3`, `IMAP`, `RDP 3389`), OSI layer/PDU identification, IPv4 subnetting & fragmentation arithmetic, store-and-forward latency formulas, DNS hierarchy ordering, and IPv6 feature checks.
> **Typical Traps**: Thinking switches separate broadcast domains without VLANs (only routers/VLANs split broadcast domains); forgetting that Fragment Offset uses **8-byte units**; using $2^m - 1$ instead of **$2^{m-1}$** for Selective Repeat receiver/sender windows; treating `172.32.0.1` as private (RFC 1918 Class B private range ends at `172.31.255.255`).

## Core explanation

### 1. OSI 7-Layer vs TCP/IP Model, PDUs & Network Devices

The **OSI Reference Model** standardizes communication into seven layers, whereas the practical **TCP/IP Suite** condenses them into four (or five in updated textbooks) layers.

| OSI Layer | TCP/IP Layer | PDU Name | Core Function | Key Protocols & Standards | Primary Devices |
|---|---|---|---|---|---|
| 7. **Application** | Application | Data / Message | End-user network services | HTTP/HTTPS, FTP, SMTP, POP3, IMAP, DNS, DHCP, SSH, SNMP | Gateway, WAF, L7 Proxy |
| 6. **Presentation** | Application | Data | Syntax, character encoding, encryption, compression | SSL/TLS (bridging L5–L6), MIME, JPEG, ASCII | Gateway |
| 5. **Session** | Application | Data | Dialog setup, synchronization checkpoints, session teardown | NetBIOS, RPC, PPTP | Gateway |
| 4. **Transport** | Transport | **Segment** (TCP) / **Datagram** (UDP) | End-to-end process delivery (ports), flow & congestion control | TCP, UDP, SCTP | L4 Load Balancer, Stateful Firewall |
| 3. **Network** | Internet | **Packet** | Logical addressing, routing across networks, fragmentation | IPv4, IPv6, ICMP, ARP (L2/L3 boundary), RIP, OSPF, BGP, IPsec | **Router**, L3 Switch |
| 2. **Data Link** | Network Access | **Frame** | MAC physical addressing (48-bit), framing, error/flow control | Ethernet (802.3), Wi-Fi (802.11), HDLC, PPP, STP, VLAN (802.1Q) | **Switch**, **Bridge**, NIC |
| 1. **Physical** | Network Access | **Bits** | Raw bit signaling over wire/fiber/radio, modulation, bit rate | Manchester, NRZ, Cat5e/6, Fiber, BNC, RJ-45 | **Hub**, **Repeater**, Modem |

#### Collision Domains, Broadcast Domains & Switching Modes
- **Hub / Repeater (Layer 1)**: Regenerates electrical/optical signals blindly across all ports; **1 collision domain** and **1 broadcast domain**; half-duplex sharing.
- **Bridge / Layer-2 Switch (Layer 2)**: Learns 48-bit MAC addresses in a CAM table; **each port is a separate collision domain**, reducing collisions to zero in full-duplex mode, while **all ports remain in 1 broadcast domain** unless segmented by **VLANs (IEEE 802.1Q)**.
  - **Access Port vs Trunk Port**: An **Access** port carries traffic for a single VLAN; a **Trunk** port carries tagged frames for multiple VLANs across inter-switch links.
  - **Spanning Tree Protocol (STP, IEEE 802.1D)**: Prevents infinite Layer-2 broadcast storms/loops in redundant switch topologies.
  - **Port Mirroring (SPAN)**: Copies switch port traffic to a monitoring port so a sniffer/IDS (`tcpdump`/Wireshark in promiscuous mode) can inspect packets.
- **Router (Layer 3)**: Routes IP packets between subnets; **each router interface terminates both collision and broadcast domains**.
- **Transmission Modes**: **Simplex** (unidirectional, e.g., keyboard/broadcast TV), **Half-Duplex** (bidirectional, one at a time, e.g., walkie-talkie/legacy hub), **Full-Duplex** (simultaneous bidirectional, e.g., switched Ethernet).

### 2. Physical Layer Formulas, Media & Delay Math

- **Nyquist Bit Rate (Noiseless Channel)**: $C = 2 B \log_2 L\text{ bps}$ (where $B$ = bandwidth in Hz, $L$ = discrete signal levels).
- **Shannon Capacity (Noisy Channel)**: $C = B \log_2(1 + \text{SNR})\text{ bps}$ (where $\text{SNR} = 10^{\text{SNR}_{\text{dB}}/10}$ is linear power ratio, NOT dB directly!).
- **Four Components of Nodal Delay**:
  - **Transmission Delay ($T_t$)**: Time to push all $L$ bits onto the wire at bandwidth $R$ bps: $T_t = \frac{L}{R}$.
  - **Propagation Delay ($T_p$)**: Time for one bit to travel distance $d$ at speed $v$: $T_p = \frac{d}{v}$ (approx. $2 \times 10^8\text{ m/s}$ in copper/fiber).
  - **Processing Delay** (header lookup/CRC) + **Queuing Delay** (buffer wait).
- **Store-and-Forward Packet Switching Formula**: Sending a packet of size $L$ bits through **$N$ intermediate routers** (which creates **$N + 1$ links**, each of rate $R$ bps), ignoring propagation/processing/queuing delays, incurs total transmission delay:
  $$T_{\text{total}} = (N + 1) \cdot \frac{L}{R}$$
  *(Because each router receives the entire $L$-bit packet before forwarding it onto the next link).*
- **Media & Connectors**: **100Base-TX** (Fast Ethernet over Cat5 UTP, RJ-45) has a **100-meter** single-segment cable limit; coaxial cable uses **BNC** connectors; optical fiber operates via total internal reflection (Single-Mode Fiber for long distance, Multi-Mode for campus backbones).

### 3. Data Link Layer: Framing, Error Control, ARQ & MAC

- **Framing**: Byte-oriented (Byte Stuffing with `ESC`/`FLAG`) vs **Bit-oriented** (e.g., **HDLC**, using flag `01111110`; **Bit Stuffing** inserts a `0` after five consecutive `1`s in data so the flag pattern never occurs inside payload).
- **Error Detection & Correction**:
  - **CRC (Cyclic Redundancy Check)**: Appends $r$ zero bits (where generator polynomial has degree $r$, length $r+1$ bits), performs modulo-2 XOR division, and appends the $r$-bit remainder. Detects all single-bit, double-bit, odd-numbered errors (if $x+1$ divides $G(x)$), and burst errors up to length $r$.
  - **Hamming Distance & Code**: Minimum Hamming distance $d_{\min} \ge t + 1$ **detects** up to $t$ bit errors; $d_{\min} \ge 2t + 1$ **corrects** up to $t$ bit errors. Minimum parity bits $r$ for $m$ data bits satisfies **$2^r \ge m + r + 1$**.

#### Sliding Window ARQ Protocols Cheat Table ($m$-bit Sequence Number)

Let $a = \frac{T_p}{T_t}$ (propagation-to-transmission ratio) and sequence space $= 2^m$:

| ARQ Protocol | Sender Window ($W_s$) | Receiver Window ($W_r$) | Min Sequence Numbers Required | Efficiency ($\eta$) | Retransmission Behavior |
|---|---|---|---|---|---|
| **Stop-and-Wait** | $1$ | $1$ | $2$ ($m=1$ bit) | $\eta = \frac{1}{1 + 2a}$ | Sends 1 frame, waits for ACK |
| **Go-Back-N (GBN)** | $2^m - 1$ | $1$ | $W_s + 1$ | $\eta = \frac{N}{1 + 2a}$ (if $N < 1+2a$, else $1$) | Cumulative ACK; discards out-of-order frames; resends all frames from lost one onward |
| **Selective Repeat (SR)** | **$2^{m-1}$** | **$2^{m-1}$** | $W_s + W_r = 2^m$ | Same ceiling as GBN, far less bandwidth wasted on loss | Individual ACK + out-of-order receiver buffering; $W_s + W_r \le 2^m$ prevents sequence wrap-around ambiguity |

*(With packet loss probability $p$, Stop-and-Wait efficiency drops to $\frac{1 - p}{1 + 2a}$).*

#### Multiple Access (MAC) Protocols
- **Pure ALOHA**: Transmit anytime; vulnerable time $= 2 T_t$; max throughput $S_{\max} = \frac{1}{2e} \approx \mathbf{18.4\%}$ at $G = 0.5$.
- **Slotted ALOHA**: Transmit only at slot boundaries; vulnerable time $= T_t$; max throughput $S_{\max} = \frac{1}{e} \approx \mathbf{36.8\%}$ at $G = 1$.
- **CSMA/CD (IEEE 802.3 Wired Ethernet)**: Carrier Sense Multiple Access with Collision Detection + Jam signal + Binary Exponential Backoff ($[0, 2^{\min(k,10)}-1]$ slots).
  - **Minimum Frame Size Condition**: Sender must still be transmitting when the worst-case collision signal returns ($T_t \ge 2 T_p$):
    $$L_{\min} = 2 \cdot T_p \cdot R = \frac{2 \cdot d \cdot R}{v}$$
    *(Standard 10 Mbps Ethernet over 2500 m $\implies L_{\min} = 512\text{ bits} = \mathbf{64\text{ bytes}}$.)*
- **CSMA/CA (IEEE 802.11 Wi-Fi)**: Wireless radios cannot reliably detect collisions while transmitting, so 802.11 uses **Collision Avoidance** via DIFS/SIFS inter-frame spacing, random backoff, mandatory link-layer **ACK**, and optional **RTS/CTS** handshaking to solve the **Hidden Node Problem**.

### 4. Network Layer: IPv4, Subnetting, IPv6, Support Protocols & Routing

#### IPv4 Header & Fragmentation Rules
- Minimum IPv4 header = **20 bytes** (`IHL = 5` in 4-byte words; max = **60 bytes** with options).
- **TTL (Time to Live)**: 8-bit counter decremented by **1 at every router**; if TTL hits `0`, the packet is dropped and `ICMP Time Exceeded` is returned, preventing infinite routing loops.
- **DF (Don't Fragment) Bit**: If `DF = 1` and packet size exceeds outgoing interface MTU, the router **drops the packet and sends an ICMP "Fragmentation Needed" (Type 3, Code 4)** message back to the source (used by Path MTU Discovery).
- **Fragmentation Math**: Every non-final fragment's payload size (excluding the 20-byte IP header) **must be divisible by 8 bytes**, because **Fragment Offset** measures offset in **8-byte (64-bit) units**. Non-final fragments set `MF (More Fragments) = 1`; the last fragment sets `MF = 0`. *(Exam shortcut: if a problem explicitly says "ignore header overhead, MTU = 1500 bits, packet = 2000 bits", it creates 2 fragments: 1500 bits and 500 bits.)*

#### IPv4 Classful Address Table & Private Ranges

| Class | 1st Octet Prefix | 1st Octet Range | Default Mask | Network / Host Bits | Special / Private Ranges (RFC 1918 & Reserved) |
|---|---|---|---|---|---|
| **Class A** | `0...` | `1 – 126` | `/8` (`255.0.0.0`) | 7 net / 24 host ($2^7-2 = 126$ nets; $2^{24}-2$ hosts) | **`0.0.0.0/8`** unspecified; **`127.0.0.0/8`** loopback; **Private: `10.0.0.0 – 10.255.255.255`** (`/8`) |
| **Class B** | `10...` | `128 – 191` | `/16` (`255.255.0.0`) | 14 net / 16 host ($2^{14} = 16,384$ nets; $65,534$ hosts) | **`169.254.0.0/16`** APIPA link-local; **Private: `172.16.0.0 – 172.31.255.255`** (`/12`) |
| **Class C** | `110...` | `192 – 223` | `/24` (`255.255.255.0`) | 21 net / 8 host ($2^{21} = 2,097,152$ nets; $254$ hosts) | **Private: `192.168.0.0 – 192.168.255.255`** (`/16`) |
| **Class D** | `1110...` | `224 – 239` | — | **Multicast** (no host ID) | `224.0.0.5/6` OSPF, `224.0.0.9` RIPv2 |
| **Class E** | `1111...` | `240 – 255` | — | **Experimental / Reserved** | `255.255.255.255` limited broadcast |

*(Trap check: `172.32.0.1` and `172.15.0.1` are **Public** IPs, NOT private!)*

#### CIDR & Subnetting Cheat Table (`/24` to `/30`)

For prefix `/p`: host bits $h = 32 - p$, total addresses $= 2^h$, usable host IPs $= 2^h - 2$ (excluding network ID and directed broadcast), and block size in the active octet $= 256 - \text{mask\_octet}$.

| CIDR | Subnet Mask | Host Bits ($h$) | Total Addresses ($2^h$) | Usable Hosts ($2^h - 2$) | Subnets inside one `/24` |
|---|---|---|---|---|---|
| **`/24`** | `255.255.255.0` | 8 | 256 | **254** | 1 |
| **`/25`** | `255.255.255.128` | 7 | 128 | **126** | 2 |
| **`/26`** | `255.255.255.192` | 6 | 64 | **62** | 4 |
| **`/27`** | `255.255.255.224` | 5 | 32 | **30** | 8 |
| **`/28`** | `255.255.255.240` | 4 | 16 | **14** | 16 |
| **`/29`** | `255.255.255.248` | 3 | 8 | **6** | 32 |
| **`/30`** | `255.255.255.252` | 2 | 4 | **2** (Point-to-point WAN) | 64 |

*(Note: `/31` is used for point-to-point router links per RFC 3021 saving IPv4 space; `/32` denotes a single host route. When modern CIDR/subnet-zero rules apply, borrowing $s$ bits creates **$2^s$** subnets, e.g., Class B `/16` needing $\ge 1024 = 2^{10}$ subnets borrows 10 bits $\implies /26 = \text{255.255.255.192}$.)*

#### IPv4 Support Protocols & IPv6 Essentials
- **ARP (Address Resolution Protocol)**: Resolves known **IPv4 $\to$ MAC** on a local broadcast domain (ARP Request = Layer-2 broadcast `FF:FF:FF:FF:FF:FF`; ARP Reply = unicast). **RARP** maps MAC $\to$ IP (superseded by DHCP).
- **DHCP (UDP 67 server / 68 client)**: Dynamic IP + mask + gateway + DNS lease via **DORA** (**D**iscover broadcast $\to$ **O**ffer $\to$ **R**equest broadcast $\to$ **A**cknowledge).
- **ICMP (Internet Control Message Protocol, Protocol 1)**: Error reporting and diagnostics (`ping` uses Echo Request Type 8 / Echo Reply Type 0; `traceroute` exploits `TTL=1,2,3...` triggering ICMP Time Exceeded Type 11).
- **NAT / PAT (Network/Port Address Translation)**: Translates internal RFC 1918 private IPs to routable public IPs; PAT multiplexes thousands of private hosts onto one public IP using unique source TCP/UDP port numbers.
- **IPv6 (128-bit)**: Written as 8 groups of 4 hex digits separated by colons (`::` compresses consecutive zero groups **at most once**). Fixed **40-byte** header (no header checksum, no router fragmentation — source uses PMTUD, **Hop Limit** replaces TTL). Built-in **IPsec** support (mandatory design feature in original RFCs, optional in IPv4) and vast $2^{128}$ space **eliminates the architectural need for NAT**.
  - `::1` = Loopback; `FE80::/10` = **Link-Local**; `FF00::/8` = Multicast; `2000::/3` = Global Unicast.

#### Routing Protocols Comparison

| Protocol | Category | Algorithm | Metric | Transport / Protocol | Key Trait / Exam Trap |
|---|---|---|---|---|---|
| **RIP (v1/v2)** | Interior (IGP) — **Distance Vector** | **Bellman-Ford** | Hop Count (**Max 15**, 16 = unreachable) | UDP port **520** | Slow convergence; **Count-to-Infinity** solved via Split Horizon & Poison Reverse |
| **OSPF** | Interior (IGP) — **Link State** | **Dijkstra (SPF)** | Cost ($10^8 / \text{Bandwidth}$) | IP Protocol **89** | Fast convergence; hierarchical Areas (Area 0 = backbone); exchanges LSAs |
| **BGP (v4)** | Exterior (EGP) — **Path Vector** | Policy-based AS-Path | AS-Path + Policy Attributes | TCP port **179** | Backbone routing protocol of the Internet; prevents inter-AS loops via AS-Path |

### 5. Transport Layer (TCP vs UDP) & Application Protocols

- **TCP (Connection-Oriented, Reliable Byte Stream)**: 20–60 byte header.
  - **Sequence & Acknowledgment Numbers**: Ensure **ordered, lossless delivery** and duplicate detection across unordered IP packets.
  - **Flow Control (Receiver-driven)**: Uses TCP `rwnd` (**Window Size** field) so a fast sender does not overwhelm a slow receiver's buffer.
  - **Congestion Control (Network-driven)**: Uses `cwnd` (`effective window = min(cwnd, rwnd)`):
    1. **Slow Start**: `cwnd` doubles every RTT (exponential: $1, 2, 4, \dots$ MSS) until hitting `ssthresh`.
    2. **Congestion Avoidance (AIMD)**: Additive Increase (+1 MSS per RTT), Multiplicative Decrease on loss.
    3. **Loss Reaction**: On **Timeout**, both **TCP Tahoe** and **TCP Reno** set `ssthresh = cwnd/2` and drop `cwnd = 1 MSS`. On **3 Duplicate ACKs**, **TCP Tahoe** drops `cwnd` to `1 MSS`, whereas **TCP Reno** performs **Fast Retransmit & Fast Recovery** (`ssthresh = cwnd/2`, `cwnd = ssthresh` instead of resetting to 1).
- **UDP (Connectionless, Unreliable)**: Minimal **8-byte** header (Source Port, Dest Port, Length, Checksum); zero handshake/retransmission overhead; ideal for **DNS, DHCP, SNMP, VoIP/streaming, TFTP**.

```mermaid
sequenceDiagram
  participant C as "Client (Host A)"
  participant S as "Server (Host B)"
  C->>S: "SYN (seq = x)"
  S-->>C: "SYN-ACK (seq = y, ack = x+1)"
  C->>S: "ACK (seq = x+1, ack = y+1)"
  Note over C,S: "Connection ESTABLISHED (Full-Duplex Data)"
  C->>S: "FIN-ACK (Close Client -> Server)"
  S-->>C: "ACK"
  S-->>C: "FIN-ACK (Close Server -> Client)"
  C->>S: "ACK (TIME_WAIT 2*MSL)"
```

The sequence diagram outlines TCP's **3-Way Handshake** for synchronized connection setup and **4-Way Teardown** for graceful full-duplex release. During setup, the client and server exchange initial sequence numbers (`x` and `y`) and acknowledge `x+1` and `y+1` so both sides track ordered byte streams cleanly before transmitting segments. Teardown uses separate `FIN` and `ACK` exchanges in each direction because either side can close its half of the full-duplex stream independently, ending with the initiator waiting `2 * MSL` in `TIME_WAIT` to absorb delayed packets.

#### DNS Resolution Order & Well-Known Ports Cheat Table

```mermaid
flowchart LR
  UA["Client Stub Resolver"] -->|"1. Recursive Query"| REC["Local DNS Resolver"]
  REC -->|"2. Iterative Query"| RT["Root DNS Server (.)"]
  RT -->|"3. Referral (.com/.in)"| REC
  REC -->|"4. Query TLD"| TLD["TLD Server (.com)"]
  TLD -->|"5. Referral (NS)"| REC
  REC -->|"6. Query Authoritative"| AUTH["Authoritative Name Server"]
  AUTH -->|"7. Final IP Record"| REC
  REC -->|"8. Return IP"| UA
```

The DNS resolution flowchart illustrates the exact hierarchical lookup sequence executed when resolving an uncached hostname. The local stub delegates to a **Recursive Resolver**, which iteratively queries the **Root Server** first, follows the referral to the **TLD (Top-Level Domain) Server**, and finally obtains the authoritative IP mapping from the **Authoritative Name Server** before caching and returning the address to the client.

| Port | Transport | Protocol | Critical IBPS Exam Notes |
|---|---|---|---|
| **20 / 21** | TCP | **FTP** | `21` = Control, `20` = Active Data; modes: **Stream**, **Block**, **Compressed** (reduces size for bandwidth savings) |
| **22** | TCP | **SSH / SFTP** | Encrypted remote terminal & file transfer (replaces Telnet) |
| **23** | TCP | **Telnet** | Unencrypted plaintext remote login |
| **25 / 587** | TCP | **SMTP** | **Sends/relays** email between Mail Transfer Agents (`25`) or client submission (`587`) |
| **53** | UDP / TCP | **DNS** | UDP for standard queries ($\le 512$B); TCP for zone transfers & large responses |
| **67 / 68** | UDP | **DHCP** | `67` = Server, `68` = Client (DORA IP lease) |
| **80 / 443** | TCP | **HTTP / HTTPS** | Web traffic (`443` encrypted over TLS; HTTP/3 uses QUIC over UDP `443`) |
| **110 / 143** | TCP | **POP3 / IMAP** | **Retrieves** email: **POP3 (110)** downloads & usually deletes from server; **IMAP (143)** syncs server-side folders & read/unread flags |
| **161 / 162** | UDP | **SNMP** | `161` = Agent polling, `162` = SNMP Traps |
| **445** | TCP | **SMB** | Windows file sharing (targeted by WannaCry EternalBlue) |
| **1883 / 8883** | TCP | **MQTT** | Lightweight IoT publish/subscribe messaging over constrained networks |
| **3389** | TCP/UDP | **RDP** | Windows Remote Desktop Protocol |

**Email Components Distinction**: **User Agent (UA)** = mail client UI (Outlook, Thunderbird, Gmail web UI) used to compose, send, and read email; **MTA (Mail Transfer Agent)** uses SMTP (`25`) to relay emails between mail servers; **MDA/MAA** delivers via POP3/IMAP.

## Mnemonics

- **OSI 7 Layers (Bottom to Top: 1 $\to$ 7)**: **P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way (**P**hysical, **D**ata Link, **N**etwork, **T**ransport, **S**ession, **P**resentation, **A**pplication).
- **OSI PDUs (Layers 1 $\to$ 4)**: **B**its $\to$ **F**rames $\to$ **P**ackets $\to$ **S**egments ("**B**ig **F**ish **P**refer **S**ea").
- **Private IPv4 Ranges**: **`10`** (`10.x` Class A), **`172.16–31`** (16 blocks in Class B), **`192.168`** (Class C).
- **Email Protocols**: **S**MTP = **S**end (`25`); **P**OP3 = **P**ull & purge (`110`); **I**MAP = **I**nbox stays synced on server (`143`).
- **Selective Repeat Window**: Total seq space $2^m$ splits cleanly **50-50** between sender and receiver: **$2^{m-1}$** each.
- **DNS Resolution Order**: **R-T-A** — **R**oot $\to$ **T**LD $\to$ **A**uthoritative.

## Related notes

- [[Information Security and Cryptography]]
- [[Networking Internet Ports and Cyber Hygiene]]
- [[Operating Systems and Linux]]
- [[Web Technologies and Server Stack]]
- [[Computer Fundamentals Hardware and Memory]]
- [[Banking Technology and Emerging IT]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (IBPS SO IT Mains 2025, 09 Nov 2025 — `IBPS_SO_IT_Mains_2025_Adda.pdf` Q9, Q10, Q11, Q12, Q56, Q57, Q60; hub: https://www.bankersadda.com/ibps-so-previous-year-question-paper/)**:
  - Q9: *"What is the primary purpose of sequence numbers in the TCP protocol?"* $\to$ **Answer: (d) To ensure data is delivered in correct order**.
  - Q10: *"A network has an MTU of 1500 bits. A data packet of 2000 bits needs to be transmitted. Assuming no header overhead, how many fragments will be created and what will be the size of each?"* $\to$ **Answer: (b) 2 fragments: one of 1500 bits and one of 500 bits**.
  - Q11: *"What does a router do if it receives an IP packet that is larger than the MTU of the outgoing link and the DF (Don't Fragment) bit is set?"* $\to$ **Answer: (b) Drops the packet and sends an ICMP "Fragmentation Needed" message**.
  - Q12: *"Which sequence does a DNS resolver follow to translate a domain name into its corresponding IP address?"* $\to$ **Answer: (c) Root server -> TLD server -> authoritative server -> returns IP address**.
  - Q56: Default port number used by RDP $\to$ **`3389`** **Answer: (a)**.
  - Q57: IP header field decremented at each router to prevent infinite looping $\to$ **`TTL`** **Answer: (a)**.
  - Q60: Built-in feature of IPv6 not mandatory in IPv4 $\to$ **`IPsec encryption support`** **Answer: (c)**.
- **PYQ (IBPS SO IT Mains 2024, 14 Dec 2024 — `IBPS_SO_IT_Mains_2024_Adda.pdf` Q1, Q26, Q27, Q28, Q32, Q33)**:
  - Q1: *"A packet of size L bits is transmitted from a source to a destination through N intermediate routers using store-and-forward packet switching. Each link has a transmission rate of R bits per second. Ignoring propagation, processing, and queuing delays, what is the total transmission delay?"* $\to$ **Answer: (c) $\frac{(N+1)L}{R}$**.
  - Q27: Primary function of ARP $\to$ Determine **MAC address corresponding to an IP address** **Answer: (c)**.
  - Q32: IMAP feature $\to$ Manage **server-side mailbox properties such as read status and folders** **Answer: (b)**.
  - Q33: Device supporting **port mirroring** for packet analyzers $\to$ **Switch** **Answer: (c)**.
- **PYQ (IBPS SO IT Mains 2023 & 2022 — `IBPS_SO_IT_Mains_2023_Adda.pdf` Q37, Q49, Q50; `IBPS_SO_IT_Mains_2022_Adda.pdf` Q8, Q16, Q24, Q43)**:
  - 2023 Q37: IPv6 Link-Local address prefix $\to$ **`FE80:...`** **Answer: (b)**.
  - 2023 Q49: Class B `/16` subnetted to `/20` (subnet-zero allowed) $\to$ **$2^{4} = 16$ subnets** **Answer: (b)**.
  - 2022 Q16: Class B `255.255.0.0` subnetted into at least **1024 subnets** $\to$ borrow 10 bits (`/26`) $\to$ **`255.255.255.192`** **Answer: (d)**.
  - 2022 Q8: Max single cable length of 100Base-TX Ethernet $\to$ **`100 meters`** **Answer: (a)**.
- **Expected (inspired by https://www.oliveboard.in/ibps-rrb-it-officer-syllabus/ & https://thevictorykey.com/rrb-so-it/professional-knowledge-questions)**:
  *Q: A Selective Repeat ARQ protocol uses a 4-bit sequence number field. What is the maximum sender window size and maximum receiver window size respectively?*
  (a) 15, 1 (b) 15, 15 (c) 8, 8 (d) 16, 16 (e) 7, 7.
  **Answer: (c) 8, 8**. With $m = 4$ bits, $W_s = W_r = 2^{m-1} = 2^3 = 8$.
- **Expected (inspired by https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus)**:
  *Q: What is the minimum frame size required for CSMA/CD on a 100 Mbps link of length 1000 meters if signal propagation speed is $2 \times 10^8\text{ m/s}$?*
  (a) 125 bytes (b) 250 bytes (c) 64 bytes (d) 500 bytes (e) 1000 bytes.
  **Answer: (a) 125 bytes**. $T_p = 1000 / (2 \times 10^8) = 5\ \mu\text{s}$. $L_{\min} = 2 \cdot T_p \cdot R = 2 \times 5 \times 10^{-6} \times 100 \times 10^6 = 1000\text{ bits} = 125\text{ bytes}$.

> [!summary] Quick revision
> - **PDUs**: L1 Bits $\to$ L2 **Frame** $\to$ L3 **Packet** $\to$ L4 **Segment/Datagram**.
> - **Devices**: Switch creates per-port **collision** domains (needs **VLAN** to split broadcast domains); Router splits **both**; Port Mirroring runs on Switches.
> - **ARQ**: Stop-and-Wait $\eta = \frac{1}{1+2a}$; Go-Back-N $W_s = 2^m - 1, W_r = 1$; **Selective Repeat $W_s = W_r = 2^{m-1}$**.
> - **CSMA/CD vs CA**: Ethernet CSMA/CD $L_{\min} = \frac{2dR}{v}$; Wi-Fi CSMA/CA uses RTS/CTS + ACK (Hidden Node fix).
> - **Store & Forward**: $N$ routers $\implies (N+1)$ links $\implies \frac{(N+1)L}{R}$.
> - **IPv4/IPv6**: Private IPv4 = `10.0.0.0/8`, `172.16.0.0–172.31.255.255`, `192.168.0.0/16`; `DF=1` > MTU triggers **ICMP Fragmentation Needed**; Fragment Offset is in **8-byte units**; IPv6 = 128-bit, 40B fixed header, `FE80::/10` link-local, native IPsec, no NAT needed.
> - **Routing**: RIP = Distance Vector / Bellman-Ford (max 15 hops); OSPF = Link State / Dijkstra; BGP = Path Vector (TCP 179).
> - **Ports**: FTP 20/21, SSH 22, Telnet 23, SMTP 25, DNS 53, DHCP 67/68, HTTP 80, POP3 110, IMAP 143, SNMP 161/162, HTTPS 443, MQTT 1883, RDP 3389.
