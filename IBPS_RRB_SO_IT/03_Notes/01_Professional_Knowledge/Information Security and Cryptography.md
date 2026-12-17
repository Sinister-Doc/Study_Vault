---
title: Information Security and Cryptography
syllabus_refs: [P1-1.4]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources:
  - https://www.oliveboard.in/ibps-rrb-it-officer-syllabus/
  - https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus
  - https://thevictorykey.com/rrb-so-it/professional-knowledge-questions
  - https://www.bankersadda.com/ibps-so-previous-year-question-paper/
priority: high
---

# Information Security and Cryptography

> [!exam-focus]
> **Weightage & Trend**: Expect **4–7 questions** across Cryptography (Symmetric/Asymmetric keys, DES/AES, RSA, Hashing/Salting, Digital Signatures, X.509 PKI), Access Control Models, Firewalls/IDS/IPS, and Cyber/Web Attacks (estimate derived from IBPS SO IT 2024–2025 & RRB SO IT 2016/2024 recall analyses; Adda247's 2025 SO IT breakdown counted 3 dedicated Cryptography & Network Security questions plus overlapping cyber/SQLi items).
> **Question Styles**: Key-pair selection (which key encrypts vs signs), algorithm parameter recall (DES 56-bit effective key, X.509 certificate standard), firewall generation/type classification (Stateful vs NGFW vs Proxy), OWASP attack identification (SQLi, XSS, CSRF), and matching access-control models.
> **Typical Traps**: Swapping **Public/Private key roles** between confidentiality (Receiver's Public encrypts) and Digital Signatures (Sender's Private signs); confusing **XSS** (malicious script executed in victim browser) with **CSRF** (forged authenticated request from victim browser); assuming a traditional perimeter firewall stops insider data theft; confusing **IPsec AH** (no encryption) with **ESP** (encryption + integrity).

## Core explanation

### 1. Core Security Pillars, Access Control Models & Governance

Information security architecture is anchored on the **CIA Triad**, extended by **AAA** and **Non-Repudiation**:
- **Confidentiality**: Preventing unauthorized disclosure (Encryption, Access Control).
- **Integrity**: Ensuring data is not altered in transit or at rest (Hashing, HMAC, Digital Signatures).
- **Availability**: Ensuring timely, reliable access for authorized users (Redundancy, DDoS mitigation, DRP/BCP).
- **AAA Framework**: **Authentication** (who you are — password/MFA/PKI), **Authorization** (what you may do), **Accounting / Auditing** (logging actions for traceability).
- **Non-Repudiation**: Proof that a sender cannot deny originating/signing a message — provided specifically by **Digital Signatures** (combined with asymmetric PKI).

#### Access Control Models Comparison

| Model | Access Decision Basis | Key Characteristics & Classic Security Models | Exam Trigger Phrase |
|---|---|---|---|
| **DAC** (Discretionary AC) | **Data Owner's discretion** | Owners set permissions/ACLs (`chmod` in Linux, NTFS ACLs); flexible but vulnerable to Trojans inheriting user rights | *"Access decided by the data owner"* |
| **MAC** (Mandatory AC) | **Security labels / Clearance levels** | System-enforced; users cannot override labels. **Bell-LaPadula** (Confidentiality: *No Read Up, No Write Down*); **Biba** (Integrity: *No Read Down, No Write Up*) | *"Based on security labels/classification"* |
| **RBAC** (Role-Based AC) | **Organizational Roles / Job Function** | Permissions bound to roles (`Branch_Manager`, `DBA`), users assigned to roles; simplifies least-privilege enterprise administration | *"Based on roles in an organization"* |
| **ABAC** (Attribute-Based AC) | Dynamic **Attributes** (user, resource, time, IP, location) | Fine-grained policy rules (e.g., allow CBS write only 9 AM–6 PM from internal VPN) | *"Context/policy attributes"* |
| **Zero Trust** | Continuous verification per request | **"Never trust, always verify; assume breach"** — eliminates implicit trust based on internal network location; enforces micro-segmentation & MFA | *"Never trust, always verify"* (modern architecture, not a classical OS AC model) |

### 2. Symmetric vs Asymmetric Cryptography

- **Symmetric (Secret-Key) Cryptography**: Both sender and receiver share **one identical key**. Very fast (bulk data encryption). Key-distribution scaling challenge: $n$ communicating parties require **$\frac{n(n-1)}{2}$** distinct shared keys.
  - **Stream Ciphers** (RC4, ChaCha20): Encrypt bit/byte-by-bit by XORing plaintext with a pseudorandom keystream.
  - **Block Ciphers** (DES, 3DES, AES, Blowfish): Process fixed-size blocks using **Confusion** (S-boxes hiding key-ciphertext relation) and **Diffusion** (P-boxes/permutations spreading plaintext statistics).
  - **Block Cipher Modes**: **ECB** (deterministic identical blocks $\to$ leaks patterns, avoid for multi-block data), **CBC** (XORs plaintext with previous ciphertext block using random **IV**; sequential encryption), **CTR** (turns block cipher into parallelizable stream cipher using nonce + counter), **GCM** (CTR + authentication = **AEAD**).
- **Asymmetric (Public-Key) Cryptography**: Each entity owns a mathematically linked key pair `(Public Key, Private Key)`. Scales linearly: $n$ users need **$2n$ keys**. Slower ($\sim 100\times$–$1000\times$ slower than AES), so used in **hybrid encryption** (asymmetric exchanges a symmetric session key; AES encrypts payload).

#### Symmetric & Asymmetric Algorithm Cheat Table

| Algorithm | Type | Block / Key Size | Mathematical Basis / Structure | Exam Notes |
|---|---|---|---|---|
| **DES** | Symmetric Block | 64-bit block; **56-bit effective key** (+ 8 parity bits = 64-bit input) | 16-round **Feistel** network | Broken by brute force ($2^{56}$); parity bits do not add cryptographic strength |
| **3DES (Triple DES)** | Symmetric Block | 64-bit block; 112-bit (2-key) or **168-bit** (3-key) | E-D-E (`Enc(K3, Dec(K2, Enc(K1, P)))`) | Legacy banking PIN/EMV compatibility; deprecated for new systems |
| **AES (Rijndael)** | Symmetric Block | **128-bit block**; **128 / 192 / 256-bit keys** | **SPN** (Substitution-Permutation Network); **10 / 12 / 14 rounds** | Global NIST standard; operates on $4 \times 4$ state byte matrix |
| **Blowfish / Twofish** | Symmetric Block | 64-bit (Blowfish) / 128-bit (Twofish); up to 448 / 256-bit key | 16-round Feistel | Fast, unpatented; Twofish was an AES finalist |
| **RSA** | Asymmetric | 2048–4096-bit keys | **Integer Factorization** ($n = pq$, $\phi(n) = (p-1)(q-1)$, $ed \equiv 1 \bmod \phi(n)$) | Used for both encryption and digital signatures |
| **Diffie-Hellman (DH / ECDH)** | Asymmetric Key Exchange | 2048+ bits (DH) / 256 bits (ECDH) | **Discrete Logarithm Problem** | Establishes shared secret over public channel; **vulnerable to MITM** unless authenticated |
| **ECC** (ECDSA/ECDH) | Asymmetric | **256-bit ECC $\approx$ 3072-bit RSA** security | Elliptic Curve Discrete Logarithm | Dominant in TLS 1.3, mobile, IoT, and smartcards due to tiny key/CPU footprint |

#### Critical Key-Usage Matrix (Top Exam Trap!)

| Goal | Encrypt / Sign With | Decrypt / Verify With | Security Services Achieved |
|---|---|---|---|
| **Confidentiality** | **Receiver's Public Key** | **Receiver's Private Key** | Only the intended recipient can read the plaintext |
| **Digital Signature (Auth + Non-Repudiation)** | **Sender's Private Key** (signs message **Hash**) | **Sender's Public Key** | Proves authenticity, integrity, and non-repudiation |

```mermaid
flowchart LR
  MSG["Message M"] --> H1["Hash (SHA-256) = H"]
  H1 -->|"Sign with Sender Private Key"| SIG["Digital Signature S"]
  MSG --> PKT["Transmit (M + S)"]
  SIG --> PKT
  PKT --> H2["Recompute Hash(M) = H_calc"]
  PKT -->|"Verify with Sender Public Key"| HDEC["Recovered Hash = H_orig"]
  H2 --> CMP{"H_calc == H_orig?"}
  HDEC --> CMP
  CMP -->|"Match"| OK["Authentic + Intact + Non-Repudiation"]
```

The digital signature verification diagram traces both halves of a signed transmission from creation to verification. The sender hashes message $M$ with SHA-256 and signs the compact digest—rather than the entire payload—using their **Private Key**, sending $(M, S)$ together. Upon arrival, the receiver independently hashes $M$ and decrypts/verifies $S$ with the **Sender's Public Key**; an exact match confirms integrity, sender authenticity, and non-repudiation simultaneously.

### 3. Cryptographic Hashing, Salting, HMAC & PKI

A **Cryptographic Hash Function** maps arbitrary-length input to a fixed-length digest and must satisfy:
1. **Pre-image Resistance (One-way)**: Given $h$, infeasible to recover $m$ such that $H(m) = h$.
2. **Second Pre-image Resistance**: Given $m_1$, infeasible to find $m_2 \ne m_1$ with $H(m_2) = H(m_1)$.
3. **Collision Resistance**: Infeasible to find *any* pair $m_1 \ne m_2$ with $H(m_1) = H(m_2)$.
4. **Avalanche Effect**: Flipping 1 input bit flips $\approx 50\%$ of output hash bits.

- **MD5 (128-bit)** & **SHA-1 (160-bit)**: Cryptographically broken against collisions; do not use for signatures/certificates.
- **SHA-256 / SHA-512 (SHA-2)** & **SHA-3 (Keccak)**: Current cryptographic standards.
- **Password Salting**: Appending a **unique random salt** per user before hashing (`Hash(password || salt)`) ensures identical passwords produce completely different digests, defeating **precomputed Rainbow Table** and dictionary attacks. (Slow key-derivation hashes like `bcrypt`, `Argon2`, `PBKDF2` add computational work factor.)
- **HMAC (Hash-based Message Authentication Code)**: Combines a shared secret key with a hash (`HMAC(K, M)`). Guarantees **Integrity + Authentication**, **NOT Non-Repudiation** (both sender and receiver hold $K$).
- **PKI & X.509 Digital Certificates**:
  - **X.509** is the international ITU-T standard defining digital certificate format (Subject, Public Key, Issuer CA, Validity period, Serial Number, CA Digital Signature).
  - **CA (Certificate Authority)** issues & signs certificates; **RA (Registration Authority)** verifies applicant identity; **CRL** (Certificate Revocation List) and **OCSP** (Online Certificate Status Protocol) check whether a certificate was revoked before expiry.

### 4. Network Security Protocols (TLS, IPsec, Kerberos, OAuth 2.0)

- **SSL / TLS Handshake (Port 443 for HTTPS)**:
  1. ClientHello / ServerHello negotiate cipher suite and exchange random nonces.
  2. Server sends its **X.509 certificate**; client validates the CA trust chain.
  3. Key exchange establishes a symmetric session key (**TLS 1.3** mandates **Ephemeral Diffie-Hellman ECDHE** for **Forward Secrecy** and completes the handshake in **1-RTT**, removing legacy RSA key transport and weak ciphers like RC4/MD5/SHA-1).
  4. Application traffic is encrypted symmetrically via AEAD (e.g., `AES-GCM`).
- **IPsec (Network Layer / Layer 3)**:
  - **AH (Authentication Header, IP Proto 51)**: Provides integrity and origin authentication (**NO confidentiality/encryption**).
  - **ESP (Encapsulating Security Payload, IP Proto 50)**: Provides **confidentiality (encryption)** + integrity + authentication.
  - **Transport Mode** (end-to-end host-to-host: protects IP payload only, leaves original IP header exposed) vs **Tunnel Mode** (gateway-to-gateway VPN: encrypts/encapsulates the **entire original IP packet** inside a new outer IP header).
  - **IKE** (UDP 500/4500) negotiates Security Associations (SAs).
- **Kerberos (Port 88)**: Symmetric-key Single Sign-On (SSO) authentication using tickets issued by a **KDC** (Authentication Server issues **TGT** $\to$ Ticket-Granting Server issues **Service Ticket**); relies on synchronized clocks to prevent replay.
- **OAuth 2.0**: Modern token-based **delegated authorization** framework (e.g., granting an app scoped API access via Bearer/JWT tokens without sharing user passwords; paired with OpenID Connect for SSO authentication).

### 5. Perimeter Defenses: Firewalls, IDS/IPS, DMZ, WAF & SIEM

| Control | Layer / Mode | Mechanism & Exam Distinction |
|---|---|---|
| **Static Packet Filter (1st Gen Firewall)** | L3 / L4 (Stateless) | Filters individual packets strictly by IP, port, and protocol rules without tracking connection state |
| **Circuit-Level / Application Proxy (2nd Gen)** | L4 / L5–L7 | Terminates client connection at proxy/bastion; inspects application payload, higher latency |
| **Stateful Inspection / Dynamic Packet Filter (3rd Gen & NGFW)** | L3–L7 (Stateful + DPI) | Tracks active connection **state table** (TCP handshake/session context) so return traffic is dynamically validated; **Next-Generation Firewalls (NGFWs)** add L7 application awareness and IPS |
| **WAF (Web Application Firewall)** | L7 HTTP/HTTPS | Specifically blocks web payloads like **SQL Injection**, **XSS**, and **CSRF** |
| **IDS vs IPS** | **IDS** = Out-of-band / Passive; **IPS** = Inline / Active | **IDS** detects and alerts only; **IPS** drops malicious packets in real time. **NIDS** inspects network packets; **HIDS** monitors host logs/file integrity. **Signature-based** (known attacks, low false positives, misses zero-day) vs **Anomaly-based** (catches zero-day, higher false positives) |
| **DMZ (Demilitarized Zone)** | Perimeter subnet | Isolates public-facing servers (Web, Mail, DNS proxies) between external and internal firewalls so a breached web server cannot directly reach the internal LAN/DB |
| **SIEM & DLP** | Monitoring / Data Control | **SIEM** aggregates & correlates logs across devices for SOC detection; **DLP** blocks unauthorized exfiltration of sensitive PII/PAN |

*(Hardware Firewall Limitation Trap: A traditional perimeter hardware firewall **cannot effectively stop data theft by authorized internal users** operating inside the trusted LAN.)*

```mermaid
flowchart LR
  INET["Untrusted Internet"] --> EXT["External NGFW + WAF"]
  EXT -->|"Public Ports 80/443"| DMZ["DMZ (Web / Mail Proxies)"]
  DMZ --> INTFW["Internal Firewall + Inline IPS"]
  INTFW -->|"Restricted App Queries"| LAN["Internal LAN and Core DB"]
  LAN -.->|"Telemetry Logs"| SIEM["SIEM + SOC Monitoring"]
```

The perimeter defense-in-depth diagram shows how layered network security isolates public services from sensitive internal databases. External traffic passes first through an **External NGFW and WAF** into a **DMZ** hosting public web and mail proxies, ensuring no direct Internet-to-database path exists. Traffic from the DMZ must traverse an **Internal Firewall and inline IPS** before reaching the **Internal LAN and Core DB**, while all network and host events feed a **SIEM** for real-time SOC correlation.

### 6. Cyber Attacks, OWASP Web Threats & Cyber Kill Chain

| Attack | Category & Mechanism | Primary Mitigation |
|---|---|---|
| **SQL Injection (SQLi)** | Injecting SQL syntax into unsanitized user input to alter backend database queries (root cause: **lack of input validation / string concatenation**) | **Parameterized Queries (Prepared Statements)** + strict input validation + least-privilege DB account |
| **Cross-Site Scripting (XSS)** | Injecting malicious JavaScript into a trusted web page so it executes in a victim's browser (Stored, Reflected, DOM-based) | Context-aware **Output Encoding**, input sanitization, `HttpOnly` cookies, Content Security Policy (CSP) |
| **Cross-Site Request Forgery (CSRF)** | Tricking an already-authenticated user's browser into sending an unintended state-changing HTTP request to a trusted site | **Anti-CSRF synchronizer tokens**, `SameSite=Strict/Lax` cookie attribute, re-authentication |
| **MITM & Replay Attack** | **MITM**: attacker intercepts/relays traffic between two parties; **Replay**: resends captured valid credentials/tokens | Mutual TLS/certificate pinning (MITM); cryptographic **Nonces**, **Timestamps**, and sequence numbers (Replay) |
| **ARP Spoofing / DNS Spoofing** | Forging MAC-to-IP ARP replies on LAN or corrupting DNS cache records to redirect traffic | Dynamic ARP Inspection (DAI) & static ARP; **DNSSEC** |
| **Evil Twin Attack** | Deploying a rogue Wi-Fi Access Point mimicking a legitimate SSID to harvest credentials/traffic | 802.1X mutual auth / WPA3, VPNs, certificate checks |
| **Watering Hole Attack** | Compromising a legitimate third-party website frequently visited by a targeted user group to infect them with malware | Browser patching, network isolation, endpoint EDR |
| **DoS / DDoS Variants** | **SYN Flood**: half-open TCP handshakes exhausting backlog; **Smurf Attack**: spoofed **ICMP echo requests to broadcast address** amplifying replies at victim; **HTTP Flood**: L7 request exhaustion | **SYN Cookies**; disabling directed broadcast (Smurf); rate limiting, CDN/WAF scrubbing |
| **Ransomware & Zero-Day** | **Ransomware**: encrypts files and demands ransom; **Zero-Day**: exploits an unpatched, unknown vulnerability with no vendor fix yet | Offline/immutable backups, MFA, EDR/network segmentation |

**Lockheed Martin Cyber Kill Chain (7 Phases)**:
1. **Reconnaissance** (footprinting/scanning target) $\to$
2. **Weaponization** (**coupling a malicious payload with an exploit** into a deliverable artifact) $\to$
3. **Delivery** (phishing email, USB, watering hole) $\to$
4. **Exploitation** (triggering vulnerability on target) $\to$
5. **Installation** (dropping persistent backdoor/RAT) $\to$
6. **Command & Control (C2)** (remote channel back to attacker) $\to$
7. **Actions on Objectives** (data exfiltration, ransomware encryption).

## Mnemonics

- **Asymmetric Keys (C vs S)**: **C**onfidentiality = Receiver's **P**ublic encrypts, Receiver's **P**rivate decrypts; **S**ignature = **S**ender's **P**rivate signs, **S**ender's **P**ublic verifies.
- **IPsec AH vs ESP**: **A**H = **A**uth only (no secrecy); **E**SP = **E**ncryption + Auth.
- **DES vs AES**: **DES** = 64-bit block, **56**-bit effective key; **AES** = **128**-bit block, 128/192/256-bit key (**10/12/14** rounds).
- **XSS vs CSRF**: **XSS** exploits the user's trust in a **site** (runs malicious JS inside victim browser); **CSRF** exploits a **site's** trust in the user's **browser** (forged request riding existing session cookie).
- **Cyber Kill Chain (R-W-D-E-I-C-A)**: **R**ed **W**olf **D**estroys **E**very **I**nsecure **C**omputer **A**round (**R**econ, **W**eaponization, **D**elivery, **E**xploitation, **I**nstallation, **C**2, **A**ctions).

## Related notes

- [[Data Communication and Computer Networks]]
- [[Networking Internet Ports and Cyber Hygiene]]
- [[DBMS and SQL Fundamentals]]
- [[Web Technologies and Server Stack]]
- [[Banking Technology and Emerging IT]]
- [[Operating Systems and Linux]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (IBPS SO IT Mains 2025, 09 Nov 2025 — `IBPS_SO_IT_Mains_2025_Adda.pdf` Q13, Q14, Q15, Q16, Q17, Q39; hub: https://www.bankersadda.com/ibps-so-previous-year-question-paper/)**:
  - Q13: *"Which of the following is the standard used for digital certificates in a public key infrastructure?"* $\to$ **Answer: (b) X.509**.
  - Q14: *"In Asymmetric Encryption, which key is used to encrypt the message before sending?"* $\to$ **Answer: (b) Receiver's public key**.
  - Q15: Match Access Control Models $\to$ **Zero Trust** = *Never trust, always verify (assume breach)*; **DAC** = *Access decided by the data owner*; **MAC** = *Based on security labels/classification*; **RBAC** = *Based on roles in an organization* **Answer: (a)**.
  - Q16: *"Which of the following best describes a Watering Hole Attack?"* $\to$ **Answer: (c) Infecting a commonly visited website to target a specific group of users**.
  - Q17: Technique preventing SQL Injection $\to$ **Validating and sanitizing user inputs** (alongside parameterized queries) **Answer: (c)**.
  - Q39: *"Which of the following is mainly used for non-repudiation in cybersecurity?"* $\to$ **Answer: (d) Digital signature**.
- **PYQ (IBPS SO IT Mains 2024, 14 Dec 2024 — `IBPS_SO_IT_Mains_2024_Adda.pdf` Q23, Q24, Q35, Q37, Q41, Q43, Q52, Q60)**:
  - Q23: Next-Generation Firewalls primarily belong to **Third Generation Firewall** **Answer: (c)**.
  - Q41: Phase in Cyber Kill Chain combining malicious payload with exploit $\to$ **Weaponization** **Answer: (b)**.
  - Q43: Attack causing logged-in browser to send unauthorized requests without consent $\to$ **CSRF** **Answer: (c)**.
  - Q52: Firewall monitoring state of every connection $\to$ **Dynamic Packet Filtering Firewall** (Stateful) **Answer: (d)**.
  - Q60: Rogue Wi-Fi AP imitating legitimate Wi-Fi to steal credentials $\to$ **Evil twin attack** **Answer: (b)**.
- **PYQ (IBPS SO IT Mains 2023 & 2022 — `IBPS_SO_IT_Mains_2023_Adda.pdf` Q33, Q40, Q60; `IBPS_SO_IT_Mains_2022_Adda.pdf` Q14, Q18)**:
  - 2023 Q33: Spoofed ICMP echo requests to broadcast addresses flooding victim $\to$ **Smurf Attack** **Answer: (c)**.
  - 2023 Q40: **Salting** adds a random value before hashing to make each password hash unique **Answer: (b)**.
  - 2022 Q14: Effective encryption key length of DES excluding parity bits $\to$ **56 bits** **Answer: (b)**.
  - 2022 Q18: Injecting malicious scripts into trusted websites targeting users $\to$ **XSS** **Answer: (c)**.
- **Expected (inspired by https://www.oliveboard.in/ibps-rrb-it-officer-syllabus/ & https://thevictorykey.com/rrb-so-it/professional-knowledge-questions)**:
  *Q: In an IPsec site-to-site VPN between two bank branch gateways requiring confidentiality, integrity, and concealment of internal branch IP headers, which combination should be configured?*
  (a) AH in Transport Mode (b) AH in Tunnel Mode (c) ESP in Transport Mode (d) ESP in Tunnel Mode (e) TLS in Transport Mode.
  **Answer: (d) ESP in Tunnel Mode**. Only **ESP** encrypts traffic, and **Tunnel Mode** encapsulates and hides the entire original IP packet inside a new outer gateway IP header.
- **Expected (inspired by https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus)**:
  *Q: For a team of 12 banking officers communicating confidentially pairwise using pure symmetric encryption versus asymmetric encryption, how many total keys are required respectively?*
  (a) 66, 24 (b) 132, 24 (c) 66, 12 (d) 144, 24 (e) 24, 66.
  **Answer: (a) 66, 24**. Symmetric $= n(n-1)/2 = 12 \times 11 / 2 = 66$; Asymmetric $= 2n = 24$.

> [!summary] Quick revision
> - **Key Rule**: Confidentiality encrypts with **Receiver's Public**; Digital Signatures sign the hash with **Sender's Private** (guaranteeing **Non-Repudiation**).
> - **Key Sizes**: **DES** = 56-bit effective (64-bit block); **AES** = 128-bit block, 128/192/256-bit key (10/12/14 rounds); **MD5** = 128-bit; **SHA-1** = 160-bit; **SHA-256** = 256-bit; **ECC 256-bit $\approx$ RSA 3072-bit**.
> - **PKI & Certs**: Digital certificate standard = **X.509**; Revocation via **CRL / OCSP**; **Salting** defeats Rainbow Tables.
> - **Access Control**: **DAC** (owner decides), **MAC** (security labels), **RBAC** (roles), **Zero Trust** (*never trust, always verify*).
> - **Protocols**: **IPsec ESP** encrypts (AH only authenticates); **Tunnel mode** wraps full IP packet; **Kerberos** (port 88) = ticket SSO; **OAuth 2.0** = token authorization.
> - **Perimeters**: **Stateful/Dynamic** firewall tracks connections; **IDS** = passive alert, **IPS** = inline block; **DMZ** isolates public servers.
> - **Attacks**: **SQLi** (prepared statements), **XSS** (script in victim browser), **CSRF** (forged request from logged-in browser), **Smurf** (ICMP broadcast), **Evil Twin** (rogue Wi-Fi), **Watering Hole** (infected target-group site), **Weaponization** (payload + exploit in Cyber Kill Chain).
