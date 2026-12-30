---
title: Science and Technology in Karnataka Administration (FDA)
syllabus_refs: [P1-1.13]
syllabus_refs_partial: []
last_verified: 2026-12-30
sources:
  - https://timesofindia.indiatimes.com/city/bengaluru/karnataka-launches-indias-first-online-transferable-development-rights-exchange-to-boost-land-acquisition/articleshow/137085747.cms
  - https://www.pib.gov.in/PressReleasePage.aspx?PRID=2012355
  - https://www.pib.gov.in/PressReleasePage.aspx?PRID=2350311&lang=1&reg=3
  - https://www.cert-in.org.in
  - https://www.indiacode.nic.in
  - https://legislative.gov.in
  - https://sevasindhu.karnataka.gov.in
  - https://www.isro.gov.in/ISRO_EN/Achievements_of_Department_of_Space_2026.html
priority: high
---

# Science & Technology in Karnataka Administration

> [!exam-focus] How KEA Tests Karnataka e-Governance & S&T Admin (FDA)
> Weightage note: **estimate, derived from syllabus line `P1-1.13` & KEA Paper-1 patterns (2023–2026)** — KEA loves **Portal → Department → Purpose** match tables (e.g., *FRUITS* vs *Kutumba*, *Mojini* vs *Dishaank*, *e-Swathu* vs *Bhoomi*), **launch years & Acts** (**Sakala Act 2011**, **IT Act 2000**, **DPDP Act 2023**), and **"first in India"** tags — especially Karnataka's **brand-new Online TDR Exchange (27 Dec 2026)**! Pair this with [[Computer_Knowledge_Complete]] (Paper-2 networking/security overlaps heavily).

---

## 1. Karnataka's Flagship e-Governance Stack (Verified Official Stack)

```mermaid
flowchart TD
    L1["Land & Property Layer"] --> B1["Bhoomi (RTC/Pahani, 2000)"]
    L1 --> B2["Kaveri 2.0 (Deeds/EC, 2023)"]
    L1 --> B3["Mojini (Survey/Phodi) & Dishaank (GIS, 2018)"]
    L1 --> B4["e-Swathu (Rural Form 9/11, 2013) & TDR (2026)"]
    L2["Citizen Delivery Layer"] --> C1["Seva Sindhu (G2C, 2018) & Sakala (2012)"]
    L2 --> C2["Nadakacheri / AJSK (2012) & KarnatakaOne"]
    L3["DBT, Treasury & PRI Layer"] --> D1["FRUITS (Farmers, Dec 2020) & Kutumba (Family, 2020)"]
    L3 --> D2["Khajane II (2015), KPPP (2006), Panchatantra 2.0 (2023)"]
```

This diagram groups Karnataka's digital administration into three interoperable layers. The land-record stack digitizes ownership, deeds, surveys, GIS boundaries, rural e-khatas, and urban TDR trading; the citizen layer funnels certificates and time-bound guarantees through unified portals; and the backend layer powers treasury payments, procurement, Gram Panchayats, and beneficiary registries for direct benefit transfer (DBT).

| Portal / Platform | Launch | Dept / Agency | Core Official Purpose |
| --- | --- | --- | --- |
| **Bhoomi** | **2000** | Revenue Dept | Online **agricultural land records**: **RTC / Pahani**, mutation extracts, i-RTC |
| **Karnataka One / Bangalore One** | **2005** *(BLR One)* | Dept of e-Governance | Walk-in + online single-window **G2C/G2B utility bills, taxes & certificates** |
| **e-Procurement / KPPP** | **2006** | Finance / Centre for e-Gov | Transparent **online government tendering** (now *Karnataka Public Procurement Portal*) |
| **Sakala** *(Act 2011)* | **2 Apr 2012** *(statewide)* | Sakala Mission (DPAR) | **Guaranteed time-bound service delivery** with delay penalties & tracking |
| **Nadakacheri / Atalji Janasnehi Kendra (AJSK)** | **25 Dec 2012** | Revenue Dept *(upgraded Nemmadi)* | Hobli-level **caste, income, residence & widow certificates** |
| **e-Swathu** *(+ 2.0, late 2025)* | **Jun 2013** *(mandatory 14/15 Jun)* | RDPR / NIC | Non-agricultural **rural property e-Khata** (**Forms 9, 11A, 11B**) |
| **Khajane II (K2)** | **12 Sep 2015** *(contract 2011)* | Finance / Treasury | Integrated **financial & treasury system** (budgeting, bills, pensions, receipts) |
| **Seva Sindhu** | **2018** *(pilot May 2017)* | CeG / e-Gov | Unified single-window **G2C portal** for welfare schemes & certificates |
| **Dishaank** | **2018** | **KSRSAC** / Revenue | GPS mobile app to check **private vs govt/lake/rajakaluve land** survey boundaries |
| **Mojini** | Ongoing SSLR | Survey, Settlement & Land Records | Online **land survey, sub-division & phodi sketch** tracking |
| **FRUITS** | **22 Dec 2020** | Agriculture / e-Gov | *Farmer Registration & Unified Beneficiary Information System* — single **FID** for DBT, crop loans & relief (linked to Bhoomi; Canara Bank 1st pilot partner!) |
| **Kutumba** | **2020** *(pilot Aug 2019, Mandya)* | Centre for e-Governance | **Integrated family social registry** — single source of truth for welfare eligibility |
| **Kaveri 2.0** | **2023** | Stamps & Registration | Upgraded online **property registration, stamp duty, EC & marriage registration** |
| **Panchatantra 2.0** | **2023** | RDPR | Unified **Gram Panchayat governance** (HRMS, finance, tax, works tracking) |
| **TDR Online Exchange** | **27 Dec 2026** | Urban Dev / GoK | **India's 1st online Transferable Development Rights Exchange** (4.7L sqm active; 0.2 of 0.6 premium FAR must use TDR!) |

---

## 2. India's Digital Public Infrastructure (DPI) Stack

| Platform | Year | Nodal Body | What It Powers |
| --- | --- | --- | --- |
| **DigiLocker** | **Feb 2015** *(beta)* | MeitY (Digital India) | Cloud wallet for **authentic digital documents** (Aadhaar, DL, marksheets) |
| **Aadhaar Act** | **25 Mar 2016** *(assent)* | UIDAI | Statutory backing for **12-digit biometric ID** *(ID proof, NOT citizenship!)* |
| **UPI** | **11 Apr 2016** | **NPCI** | Instant real-time mobile bank-to-bank payments |
| **UMANG** | **23 Nov 2017** | MeitY / NeGD | Unified mobile app for **Central + State govt services** (EPFO, PAN, utility) |
| **Bhashini** | **2022** | MeitY | Open-source **AI Indian-language translation** (speech/text DPI) |

---

## 3. GIS, Remote Sensing & Space Tech in Karnataka

- **KSRSAC (Karnataka State Remote Sensing Applications Centre):** Nodal agency under Dept of Science & Technology applying **GIS, Remote Sensing & GNSS** for *Dishaank*, water bodies, crop mapping, drought monitoring, and disaster management
- **ISRO & Bengaluru Space Sync (2026):**
  - **NISAR** (NASA–ISRO SAR radar satellite) completed **1 year in orbit (4 Aug 2026, Bengaluru)** — **2.3L+ S-SAR products** shared via **Bhoonidhi** portal
  - **GSLV-F17 / EOS-05 (4 Sep 2026):** India's **1st imaging satellite in geosynchronous orbit**
  - **GSLV-F18 / NVS-03 (30 Oct 2026):** Restored **NavIC** PNT with 4 satellites (operational 3 Dec 2026)

---

## 4. Cybersecurity, IT Law & Data Protection

| Law / Agency | Key Year / Section | Core Exam Fact |
| --- | --- | --- |
| **IT Act, 2000** | Enacted **2000** *(amended 2008/2009)* | India's core cybercrime & e-commerce law |
| **Sec. 66A Struck Down** | **24 Mar 2015** | ***Shreya Singhal v. UoI*** struck down Sec. 66A for violating **Art. 19(1)(a)** free speech |
| **CERT-In** | Est. **Jan 2004** (**MeitY**, **Sec. 70B**) | National cybersecurity incident nodal agency (`www.cert-in.org.in`) |
| **CERT-In 2022 Directions** | **28 Apr 2022** *(Sec. 70B(6))* | Report incidents in **6 hours** · Keep ICT logs **180 days** in India · Sync clocks to **NIC/NPL NTP** servers · 5-yr KYC for VPN/Cloud/Data Centre |
| **DPDP Act, 2023** | Assent **11 Aug 2023** *(Act No. 22 of 2023)* | India's legal framework for **digital personal data processing & protection** |

```mermaid
flowchart LR
    INC["Cyber Incident Detected"] --> R6["Report to CERT-In within 6 Hours"]
    R6 --> LOG["Preserve ICT Logs 180 Days in India"]
    LOG --> NTP["Sync Clocks to NIC / NPL NTP"]
    NTP --> LAW["Backed by IT Act 2000 Sec. 70B(6)"]
```

This workflow condenses CERT-In's April 2022 cybersecurity directions, one of the most tested compliance rules in Indian IT governance. Covered organizations must notify CERT-In within six hours of detecting incidents like ransomware or data breaches, retain system logs inside India for 180 days, and synchronize clocks to official NIC or NPL time servers.

---

## 5. AI in Public Service & Late-2026 Karnataka Tech Reforms

- **IndiaAI Mission:** Union Cabinet approved **7 Mar 2024** (**₹10,371.92 crore** outlay); 7 pillars incl. **10,000+ GPUs compute**, indigenous LMMs, Datasets Platform, Application Development, FutureSkills, Startup Financing & Safe/Trusted AI
- **BharatGen (2026):** Sovereign AI suite — *Param* (2.9B LLM), *Sooktam* (TTS), *Shrutam* (ASR), *Patram 1.5* (VLM)
- **Karnataka AI & Tech Governance:**
  - **Responsible AI Committee** (headed by **Kris Gopalakrishnan**) guiding ethical AI, privacy & transparency
  - **BMR 15-Year Vision (Oct 2026):** Proposed **AI City** (modelled on Singapore's Punggol) & **AI University**
  - **Dec 2026 Digital Upgrades:** Mandatory **borewell registration mobile app** (Groundwater Amend Bill, 9 Dec 2026) · **Separate smart ID / facial verification** planned for Gruha Lakshmi & Shakti · **KEA 5th-oval OMR** anti-tampering reform (2026)
  - **AI & Judiciary Warning (Jul 2026):** SC in ***Pooja Ramesh Singh v. J&K Bank*** declared **zero tolerance** for fake AI-hallucinated legal citations!

## Mnemonics
- **Land Stack — "B-K-M-D-E":** **B**hoomi (RTC), **K**averi 2.0 (Deed/EC), **M**ojini (Survey), **D**ishaank (GIS app), **E**-Swathu (Rural Form 9/11).
- **DBT Twin Databases:** **F**RUITS = **F**armers (**Dec 2020**) · **K**utumba = Family / **K**ins (pilot 2019, statewide **2020**).
- **CERT-In "6 – 180 – 5":** **6 hrs** report · **180 days** logs · **5 yrs** VPN/cloud KYC.
- **India DPI Timeline — "D-A-U-U-B":** **D**igiLocker (2015) → **A**adhaar/UPI (2016) → **U**MANG (2017) → **B**hashini (2022).

## Related notes
- [[Computer_Knowledge_Complete]]
- [[Indian_Constitution_and_Public_Admin]]
- [[Rural_Development_Panchayat_Raj_Cooperatives]]
- [[04_Science_ISRO_Environment_CA_2026]]

## Likely questions and PYQs
- **Expected (source: https://timesofindia.indiatimes.com/city/bengaluru/karnataka-launches-indias-first-online-transferable-development-rights-exchange-to-boost-land-acquisition/articleshow/137085747.cms):** Which state launched India's first online Transferable Development Rights (TDR) Exchange on 27 December 2026? *(Karnataka)*
- **Expected (source: https://www.cert-in.org.in):** Under CERT-In's 2022 Directions issued under Section 70B(6) of the IT Act 2000, within how many hours must cyber incidents be reported, and for how long must logs be retained? *(6 hours; 180 days)*
- **Expected (source: https://sevasindhu.karnataka.gov.in):** Distinguish between *Bhoomi*, *e-Swathu*, *FRUITS*, and *Dishaank*. *(Agricultural RTC / Rural e-Khata Form 9 & 11 / Farmer DBT ID / GIS survey boundary app)*
- **Expected (source: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2012355):** What was the Union Cabinet's approved outlay for the IndiaAI Mission (7 March 2024)? *(₹10,371.92 crore)*

> [!summary] Quick revision
> - **Land Portals:** **Bhoomi** (2000, RTC) · **Kaveri 2.0** (2023, registration/EC) · **e-Swathu** (2013, rural 9/11) · **Mojini** (survey) · **Dishaank** (2018, KSRSAC GIS) · **Online TDR Exchange** (**27 Dec 2026**, India's 1st!).
> - **Service & Finance:** **KPPP/e-Proc** (2006) · **Sakala** (Act 2011, live Apr 2012) · **AJSK/Nadakacheri** (Dec 2012) · **Khajane II** (Sep 2015) · **Seva Sindhu** (2018) · **FRUITS** (**22 Dec 2020**) · **Kutumba** (2020; pilot 2019) · **Panchatantra 2.0** (2023).
> - **DPI:** DigiLocker (2015), Aadhaar/UPI (2016), UMANG (2017), Bhashini (2022), IndiaAI (**₹10,371.92 cr**, Mar 2024).
> - **Cyber & Law:** IT Act **2000** (*Shreya Singhal* struck **66A**, 2015) · CERT-In (**2004**, **6-hr** report, **180-day** logs) · **DPDP Act 2023** (assent **11 Aug 2023**).
