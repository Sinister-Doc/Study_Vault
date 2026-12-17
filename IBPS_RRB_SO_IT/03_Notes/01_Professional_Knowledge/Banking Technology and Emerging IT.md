---
title: Banking Technology and Emerging IT
syllabus_refs: [P1-1.10]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources: [https://www.ibps.in/wp-content/uploads/CRP-RRBs-XV-notification_Revised.pdf, https://www.rbi.org.in/scripts/FS_PressRelease.aspx?fn=2, https://www.npci.org.in/, https://www.bankersadda.com/ibps-so-previous-year-question-paper/, https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus, https://thevictorykey.com/rrb-so-it]
priority: high
---

# Banking Technology and Emerging IT

> [!exam-focus]
> **How this topic is tested**: Banking Technology, DR/BCP, Cloud, Data Warehousing, IoT, and AI/ML surged to **10–12 questions out of 40** in the 2025 IBPS SO IT Mains paper (*estimate, derived from 2025 Adda247/ixamBee PYQs: 3 Qs DR/BCP, 4 Qs AI/ML, 2 Qs IoT, 3 Qs Data Warehousing/ETL, plus Cloud DBaaS*). For **IBPS RRB Officer Scale-II (IT)**, this unit is doubly critical because it bridges both Professional Knowledge MCQs and **Common Interview** scenarios (CBS, ISO 8583, HSM/EMV, RBI Cyber Security Framework, RPO/RTO).

## Core explanation

### 1. Core Banking Solutions (CBS) and Indian Payment Architecture

A **Core Banking Solution (CBS)** centralizes customer accounts, GL ledgers, and transaction processing on a primary **Data Center (DC)** database so any branch, ATM, internet banking portal, or mobile channel operates on real-time balances ("anywhere, anytime banking"). Major CBS platforms deployed across Indian PSBs, RRBs, and private banks include **Infosys Finacle**, **TCS BaNCS**, and **Oracle FLEXCUBE**.

- **EOD / BOD Batch Processing**: During **End of Day (EOD)**, CBS reconciles branch ledgers, computes daily interest accruals, posts standing instructions/NACH batches, and backs up ledgers; **Begin of Day (BOD)** opens the next business date.
- **DC + Near-DR + Far-DR Topology**: Primary **DC** replicates synchronously to a **Near-DR** site (zero/near-zero data loss in the same metro region) and asynchronously to a **Far-DR** site (different seismic zone) to survive regional disasters.
- **Indian Payment Rails (cross-reference [[Digital Payments and NPCI Systems]])**:
  - **RTGS** (min ₹2 lakh, real-time gross settlement, 24×7), **NEFT** (half-hourly deferred net settlement via **SFMS** — Structured Financial Messaging System, 24×7), **IMPS** (instant 24×7 via MMID/IFSC), **UPI** (NPCI real-time mobile rail), **NACH** (bulk recurring clearing), **AePS** (Aadhaar biometric micro-ATM), **BBPS** (Bharat Bill Payment System), and **CTS** (Cheque Truncation System — transmits electronic cheque images and MICR data instead of physical paper).

### 2. ATM/POS Switching, ISO 8583, HSM, EMV, and PCI-DSS

Card and ATM networks connect POS/ATM terminals → Acquirer Switch → Card Network (`RuPay` / `Visa` / `Mastercard`) → Issuer Switch → CBS. The universal messaging protocol across ATM/POS switches is **ISO 8583**.

#### ISO 8583 Message Structure

An ISO 8583 message consists of an optional transport header followed by three mandatory parts:
1. **MTI (Message Type Indicator — 4 numeric digits)**: Tells the switch the standard version, message class, flow function, and originator:
   - *Digit 1 (Version)*: `0` = ISO 8583:1987, `1` = 1993, `2` = 2003.
   - *Digit 2 (Message Class)*: `1` = Authorization, `2` = Financial, `4` = Reversal/Chargeback, `5` = Reconciliation, `8` = Network Management.
   - *Digit 3 (Function)*: `0` = Request, `1` = Request Response, `2` = Advice, `3` = Advice Response.
   - *Digit 4 (Originator)*: `0` = Acquirer, `1` = Acquirer Repeat, `2` = Issuer, `3` = Issuer Repeat.
   - *Exam Pairs*: `0100`/`0110` (Authorization Request/Response), **`0200`/`0210`** (Financial Request/Response — cash withdrawal/purchase), `0400`/`0410` (Reversal), `0800`/`0810` (Network Echo/Key Exchange).
2. **Bitmap (Primary & Secondary — 64 bits / 8 bytes / 16 hex chars each)**:
   - **Primary Bitmap** indicates which **Data Elements (DE 1–64)** exist (`1` = present, `0` = absent).
   - **Bit 1 Rule**: If **Bit 1 = `1`**, a **Secondary Bitmap** immediately follows to map **Data Elements 65–128**; if Bit 1 = `0`, Data Elements start immediately.
3. **Data Elements (DE)**: Payload fields in fixed or LLVAR/LLLVAR length format (e.g., `DE 2` PAN, `DE 3` Processing Code, `DE 4` Amount, `DE 11` STAN, `DE 39` Response Code where `"00"` = Approved, `DE 52` Encrypted PIN Block, `DE 55` EMV ICC Chip Data).

#### HSM, EMV Chip, and PCI-DSS

- **HSM (Hardware Security Module)**: Tamper-resistant FIPS 140-2/140-3 hardware appliance attached to the banking switch. Stores the **Local Master Key (LMK)**, **Zone Master Key (ZMK)**, and **Terminal/Zone PIN Keys (TPK/ZPK)**, ensuring clear PINs never touch application server RAM. Translates **ISO 9564 PIN Blocks** (Format 0/1/3), verifies CVV/CVC, and validates EMV cryptograms.
- **EMV Chip vs Magstripe**: Static magnetic stripe tracks are trivial to clone. **EMV (Europay, Mastercard, Visa)** chips execute dynamic symmetric/asymmetric cryptography per transaction: the chip computes an **ARQC** (Authorization Request Cryptogram) verified by the issuer's HSM, which returns an **ARPC** (Authorization Response Cryptogram) to authenticate the issuer back to the card.
- **PCI-DSS (Payment Card Industry Data Security Standard)**: Mandatory global compliance standard (12 requirements) for entities storing, processing, or transmitting cardholder data—strictly forbids storing **CVV/CVC, full magnetic stripe track data, or PIN blocks** after transaction authorization.

```mermaid
flowchart LR
  ATM["ATM / POS Terminal"] -->|"ISO 8583 0200 + DE52/55"| ACQ["Acquirer Switch"]
  ACQ -->|"Card Network (RuPay/Visa)"| ISS["Issuer Switch"]
  ISS -->|"Verify PIN and ARQC"| HSM["HSM Hardware"]
  ISS -->|"Debit Ledger"| CBS["Core Banking System"]
  CBS -->|"Sync Replicate"| NDR["Near-DR (RPO ~0)"]
  CBS -->|"Async Replicate"| FDR["Far-DR (Warm / Hot)"]
```

The diagram tracks a card or ATM transaction end-to-end through the banking switch and disaster-recovery topology. The terminal wraps the request as an ISO 8583 `0200` message carrying an encrypted PIN block (`DE 52`) and EMV cryptogram (`DE 55`), routes via the card network to the issuer switch, verifies keys inside a tamper-proof HSM, posts the debit to CBS, and replicates committed state to Near-DR and Far-DR sites.

### 3. RBI Cyber Security Framework, CERT-In Rules, and DR / BCP

- **RBI Cyber Security Framework & UCB/RRB Governance**: Introduced for scheduled commercial banks (RBI Circular `2016`) and extended via graded risk-proportional tiers for Urban Cooperative Banks (`Level I–IV`, consolidated under RBI 2026 Resilience Directions) and Rural Cooperative Banks / RRBs (monitored via NABARD CSITE). Core mandates include:
  - Board-approved Cyber Security Policy and **Cyber Crisis Management Plan (CCMP)**.
  - Independent **Chief Information Security Officer (CISO)** separated from IT operations.
  - **24×7 Security Operations Center (SOC)**, network segmentation, patch/vulnerability management, and anti-APT defenses.
  - **Incident Reporting Timeline**: Banks must report unusual/adverse cyber incidents to the RBI (via **DAKSH** platform) within **2 to 6 hours** (standardized to **within 6 hours of detection**).
- **CERT-In Cyber Security Directions (28 April 2022, effective 27 June 2022)**:
  - **6-Hour Rule**: All service providers, intermediaries, data centres, and body corporates must report Annexure-I cyber incidents to **CERT-In within 6 hours** of noticing/being brought to notice.
  - **NTP Clock Sync**: Synchronize all ICT clocks to **NIC or NPL NTP servers**.
  - **Log Retention**: Retain ICT system logs securely within Indian jurisdiction for a rolling **180 days** (subscriber/KYC records for data centres, VPS, cloud, VPN providers retained for **5 years**).

#### Disaster Recovery (DR) & Business Continuity Planning (BCP)

- **ISO 22301**: International standard for **Business Continuity Management Systems (BCMS)** covering DRP and continuity objectives (tested in IBPS SO IT 2025).
- **RPO vs RTO vs MTD**:
  - **RPO (Recovery Point Objective)**: Maximum acceptable **data loss measured in time** backward from failure (determines backup/replication interval).
  - **RTO (Recovery Time Objective)**: Maximum acceptable **downtime** to restore IT service after an incident.
  - **MTD (Maximum Tolerable Downtime)**: Upper ceiling before irreversible business harm ($\text{RTO} \le \text{MTD}$); derived during **BIA (Business Impact Analysis)**.

| DR Site / Architecture | Pre-Installed Hardware | Data Sync State | Recovery Time (RTO) | Cost |
|---|---|---|---|---|
| **Hot Site** (Active-Active / Active-Passive) | Complete live duplicate infra | **Real-time synchronous/near-sync mirroring** | Minutes to near-zero | Highest |
| **Warm Site** | Servers & network ready | Periodic backup restores (hours/days lag) | Hours to days | Moderate |
| **Cold Site** | Power, cooling, floor space only | No live hardware or data; shipped on disaster | Days to weeks | Lowest |

### 4. Cloud Computing, Virtualization, and Docker Containers

- **Cloud Service Models**:
  - **IaaS (Infrastructure)**: Virtual servers, storage, networks (AWS EC2, Azure VMs, GCE).
  - **PaaS (Platform)**: Managed runtime, OS, middleware (Google App Engine, Azure App Service).
  - **SaaS (Software)**: Turnkey browser apps (**Salesforce CRM**, Microsoft 365, Gmail).
  - **DBaaS (Database)**: Managed cloud databases (**Google Cloud Firestore / Firebase** — tested in IBPS SO IT 2025!).
  - **FaaS (Function / Serverless)**: Event-driven execution (AWS Lambda).
- **Deployment Models**: Public, Private, Hybrid (private core + public burst), Community.
- **Hypervisors (VMM — Virtual Machine Monitor)**: Provide isolation and **resource allocation** (CPU, RAM, I/O) across VMs.
  - **Type 1 (Bare-Metal)**: Runs directly on physical hardware (**VMware ESXi**, **Microsoft Hyper-V**, KVM, Xen).
  - **Type 2 (Hosted)**: Runs atop a host OS (VirtualBox, VMware Workstation).
- **Docker Containers vs VMs**: Containers virtualize the **OS user-space** rather than hardware, sharing the host Linux kernel via **Namespaces** (process/network/PID isolation) and **cgroups** (CPU/RAM quotas). A `Dockerfile` builds a layered read-only **Image**, instantiated as fast, lightweight **Containers** (millisecond startup vs minutes for a full VM).

### 5. Data Warehousing, OLAP, AI/ML, IoT, and Blockchain

- **Data Warehouse & Data Mart**: A Data Warehouse is **Subject-Oriented, Integrated, Time-Variant, and Non-Volatile** (Inmon); a **Data Mart** is a **departmental subset** of a warehouse (e.g., Retail Loans Mart).
- **ETL Pipeline**: **Extract** (pull from OLTP/files) → **Transform** (**data cleaning**, deduplication, type conversion, standardization — tested in IBPS SO IT 2025!) → **Load** (populate warehouse).
- **Warehouse Schemas**:
  - **Star Schema**: Central Fact table surrounded by **denormalized** Dimension tables (fastest queries, widely used).
  - **Snowflake Schema**: Dimension tables are **normalized** into sub-dimensions (saves space, adds joins).
  - **Fact Constellation (Galaxy Schema)**: **Multiple Fact tables** sharing common Dimension tables.
- **OLTP vs OLAP & Cube Operations**:
  - **OLTP** (CBS branches): short real-time read/write transactions, 3NF, current data.
  - **OLAP** (analytics): complex aggregations, historical multi-dimensional **Data Cubes**.
  - **Cuboid**: A summarized multi-dimensional subset/view of a data cube (grouping by a subset of dimensions).
  - **5 OLAP Operations**: **Roll-up** (climb concept hierarchy / aggregate), **Drill-down** (descend to finer granularity), **Slice** (fix one dimension value to extract a sub-cube — tested in SO IT 2024), **Dice** (select ranges across 2+ dimensions), **Pivot** (rotate cube axes).

#### AI, Machine Learning, Generative AI, IoT, and Blockchain

- **Machine Learning Paradigms**:
  - **Supervised Learning** (labeled training data): Linear Regression, Logistic Regression, Decision Trees, Support Vector Machines (SVM), K-Nearest Neighbors (KNN).
  - **Unsupervised Learning** (unlabeled data): **K-Means Clustering**, Hierarchical Clustering, PCA, Apriori Association Rules.
  - **Python Ecosystem**: **Scikit-learn** (classical ML & data mining), **TensorFlow / PyTorch** (deep learning), **Pandas** (DataFrames), **NumPy** (numerical arrays — NOT a visualization tool), **Matplotlib / Tableau / Power BI** (visualization).
- **AI Search & Generative AI Concepts**:
  - **Heuristic Function $h(n)$**: Estimates the cost from current state $n$ to the goal state (used in Informed Search like A*).
  - **Feature Space**: Mathematical vector space where input data attributes are represented as vectors.
  - **Latent Space**: **Intermediary compressed abstract space** learned by generative models (Autoencoders, GANs, Diffusion models) capturing essential hidden features for generating new outputs.
- **Internet of Things (IoT)**: Interconnected network of physical objects embedded with sensors, actuators, and communication protocols exchanging real-world data over the internet. Uses **MQTT (Message Queuing Telemetry Transport)** — a lightweight **publish/subscribe** protocol over TCP designed for constrained devices and unreliable links — alongside CoAP (UDP).
- **Blockchain**: Decentralized, peer-to-peer **distributed ledger** linking blocks chronologically via cryptographic hashes; transactions validated via consensus (Proof-of-Work, Proof-of-Stake, PBFT) and automated via **Smart Contracts** (underpins cryptocurrencies like Bitcoin and permissioned banking/CBDC settlement pilots).

## Mnemonics

- **ISO 8583 MTI (`V-C-F-O`)**: **V**ersion (`0` = 1987) – **C**lass (`2` = Financial) – **F**unction (`0` = Request) – **O**riginator (`0` = Acquirer) → `0200`.
- **RPO vs RTO**: **P**oint = **P**ast data loss allowed (**P**oint in time); **T**ime = **T**ime to recover / downtime allowed.
- **6-Hour Twin Mandate**: Both **RBI** (bank cyber incidents) and **CERT-In** (2022 Directions) enforce **6-hour** incident reporting + **180-day** Indian log retention.
- **OLAP Slice vs Dice**: **Slice** cuts **1** dimension (one slice of cheese); **Dice** cuts **2+** dimensions into a smaller block.

## Related notes

- [[DBMS and SQL Fundamentals]]
- [[Information Security and Cryptography]]
- [[Data Communication and Computer Networks]]
- [[Digital Payments and NPCI Systems]]
- [[Networking Internet Ports and Cyber Hygiene]]
- [[Banking and Financial Current Affairs Jun-Dec 2026]]
- [[Software Engineering and Testing]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (`2025`, IBPS SO IT Mains, Q2, Q4, Q32, Q35, Q36, Q37, Q40, Q41, Q42, Q45, Q58 / Adda247 & ixamBee 2025 PDFs)**: Which standard covers Business Continuity/DRP (`ISO 22301`); maximum acceptable data loss in time (`RPO`); ETL phase refining/cleaning data (`Transform`); lightweight pub/sub IoT protocol (`MQTT`); non-visualization Python tool (`NumPy`); Firestore cloud model (`DBaaS`); Generative AI intermediary abstract space (`Latent Space`); unsupervised ML algorithm (`K-Means Clustering`); Python ML/data mining library (`Scikit-learn`); summarized view of a data cube (`Cuboid`); purpose of AI heuristic (`estimates cost from state to goal`). Source: [IBPS SO IT PYQs](https://www.bankersadda.com/ibps-so-previous-year-question-paper/).
- **PYQ (`2024`, IBPS SO IT Mains, Q8 & Q10 / Adda247 2024 PDF)**: Which OLAP operation extracts a sub-cube by fixing specific dimension values (`Slice`), and which warehouse schema shares common dimensions across multiple fact tables (`Fact Constellation Schema`)? Source: [IBPS SO IT PYQs](https://www.bankersadda.com/ibps-so-previous-year-question-paper/).
- **PYQ (`2022`, IBPS SO IT Mains, Q12, Q30, Q58, Q59 / Adda247 2022 PDF)**: Who develops Hyper-V (`Microsoft`), which offsite facility provides fully operational systems with real-time mirroring (`Hot site`), what is a departmental warehouse subset (`Data Mart`), and what is the classic fact-dimension warehouse model (`Star schema`)? Source: [IBPS SO IT PYQs](https://www.bankersadda.com/ibps-so-previous-year-question-paper/).
- **Expected (`P1-1.10`, source: https://www.rbi.org.in/scripts/FS_PressRelease.aspx?fn=2)**: In an ISO 8583 message, what does Bit 1 = `1` in the Primary Bitmap indicate (a Secondary Bitmap follows for DE 65–128), and what is the mandatory CERT-In incident reporting window & Indian log retention period (`6 hours` and `180 days`)?

> [!summary] Quick revision
> - **CBS** (Finacle, BaNCS, FLEXCUBE) runs **DC + Near-DR + Far-DR** with daily **EOD/BOD** batch cycles.
> - **ISO 8583**: 4-digit **MTI** (`0200`/`0210`) + 64-bit **Primary Bitmap** (Bit 1 = `1` signals **Secondary Bitmap** for DE 65–128); **HSM** guards PINs/LMK; **EMV** uses dynamic **ARQC/ARPC**.
> - **RBI Cyber Security Framework & CERT-In (2022)**: **CCMP**, **CISO**, **24×7 SOC**, **6-hour** incident reporting, **NIC/NPL NTP** sync, **180-day** log retention.
> - **DR/BCP (`ISO 22301`)**: **RPO** = max data loss; **RTO** = max downtime; **Hot Site** has real-time mirroring (fastest RTO).
> - **Cloud & Containers**: **Firestore = DBaaS**, **Salesforce = SaaS**, **Hyper-V/ESXi = Type-1 Hypervisors**, **Docker** uses kernel **Namespaces + cgroups**.
> - **Warehousing & AI**: **ETL Transform** cleans data; **Star** (denormalized), **Snowflake** (normalized), **Fact Constellation** (multi-fact); **Slice** = 1 dim, **Cuboid** = cube summary; **Scikit-learn** (ML), **K-Means** (unsupervised), **MQTT** (IoT pub/sub), **Latent space** (GenAI compressed space).
