---
title: DBMS and SQL Fundamentals
syllabus_refs: [P1-1.1]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources:
  - https://www.oliveboard.in/ibps-rrb-it-officer-syllabus/
  - https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus
  - https://thevictorykey.com/rrb-so-it/professional-knowledge-questions
  - https://www.bankersadda.com/ibps-so-previous-year-question-paper/
priority: high
---

# DBMS and SQL Fundamentals

> [!exam-focus]
> **Weightage & Trend**: Expect **8–12 questions** across DBMS, SQL, Normalization, Transactions, and Data Warehousing (estimate derived from IBPS SO IT 2024–2025 & RRB SO IT 2016/2024 recall analyses; specifically, Adda247's 2025 IBPS SO IT Mains analysis reported ~12 questions across SQL, Normalization/Architecture, Concurrency/Transactions, and Data Warehousing).
> **Question Styles**: Concept discrimination (BCNF vs 3NF, Timestamping vs 2PL, `TRUNCATE` vs `DELETE` vs `DROP`), short SQL output/query completion (`LIMIT`, `SAVEPOINT`, `GROUP BY/HAVING`, joins, triggers), Relational Algebra/TRC operator identification, and ACID/locking scenarios.
> **Typical Traps**: Confusing 3NF with BCNF when a non-superkey determines a **prime** attribute; forgetting that `TRUNCATE` is auto-committed (non-rollbackable) in dialects like MySQL/Oracle; assuming 2PL prevents deadlocks (Timestamp Ordering prevents deadlock, 2PL does not); miscounting `COUNT(*)` vs `COUNT(col)` with `NULL`.

## Core explanation

### 1. File Systems vs DBMS and Three-Schema Architecture

Traditional file-processing systems store data in separate application-specific flat files, creating **data redundancy and inconsistency**, **difficulty in accessing data**, **data isolation**, **integrity problems** (constraints buried in application code), **atomicity failures**, **concurrent-access anomalies**, and **security gaps**. A **Database Management System (DBMS)** centralizes data governance through metadata (data dictionary/catalog), declarative query engines, constraint enforcement, transaction managers, and recovery logs.

The **ANSI-SPARC Three-Schema Architecture** separates user views from physical disk layout:

| Schema Level | Also Known As | What It Defines | Data Independence Achieved |
|---|---|---|---|
| **External Level** | View Level / Subschema | Tailored user/application views hiding unauthorized columns or sensitive rows | — |
| **Conceptual Level** | Logical Schema | Complete logical structure of the database: tables, attributes, data types, relationships, integrity constraints | **Logical Data Independence**: changing conceptual schema (e.g., adding a column or splitting a table) without breaking external views |
| **Internal Level** | Physical Schema | Physical storage structures: B+ tree indexes, file organization, heap pages, compression, block offsets | **Physical Data Independence**: changing storage media, indexes, or hashing without altering logical schema (easier to achieve than logical independence) |

### 2. Data Models, ER Modeling, and Keys

**Data Models** fall into four classical/modern categories:
- **Hierarchical Model**: Tree structure (1:N parent-child only; fast traversal, rigid M:N handling).
- **Network Model**: Graph/CODASYL structure (supports M:N via owner-member sets; complex pointer navigation).
- **Relational Model** (E.F. Codd): Mathematical relations (tables) where rows are **tuples**, columns are **attributes**, allowed value sets are **domains** (enforced by domain constraints), number of attributes is **degree (arity)**, and number of tuples is **cardinality**. Tuples are unordered and distinct.
- **Entity-Relationship (ER) Model** (Peter Chen): Conceptual blueprint before relational table design.

#### ER Diagram Notation & Relational Reduction Rules

| ER Construct | Diagram Notation | Key Rule & Relational Table Mapping |
|---|---|---|
| **Strong Entity** | Single rectangle | Has its own Primary Key; maps to its own table with all simple attributes |
| **Weak Entity** | Double rectangle + dashed underline for **partial key** (discriminator) | Cannot exist without an **owner (identifying) entity** via an identifying relationship (double diamond); table PK = Owner PK + Partial Key |
| **Multi-valued Attribute** | Double oval | Cannot be stored in a single 1NF cell; maps to a **separate table** `(Entity_PK, Attribute)` with both forming the composite PK |
| **Composite Attribute** | Oval branching into sub-ovals (e.g., `Name -> First, Last`) | Flattened into individual component columns in the relational table |
| **Derived Attribute** | Dashed oval (e.g., `Age` derived from `DOB`) | Computed at query time; generally not stored physically in the normalized table |
| **1:1 Relationship** | Diamond with `1 — 1` | Merge into one table (if total participation) or place PK of either entity as FK in the other (prefer the side with **total participation** to avoid `NULL`s) |
| **1:N Relationship** | Diamond with `1 — N` | Place the PK of the **`1`-side** entity as a Foreign Key inside the **`N`-side** table |
| **M:N Relationship** | Diamond with `M — N` | Always requires a **separate junction/bridge table** whose composite PK is `(PK_Entity1, PK_Entity2)` plus any relationship attributes |

#### Keys & Referential Integrity

| Key Type | Definition | Nulls / Duplicates Allowed? | Exam Trap |
|---|---|---|---|
| **Super Key (SK)** | Any attribute set that uniquely identifies a tuple; if $K$ is a SK, any superset of $K$ is also a SK | Depends on subset | Not every Super Key is minimal; a table with $n$ attributes and 1 single-attribute key has $2^{n-1}$ super keys |
| **Candidate Key (CK)** | **Minimal** Super Key (no proper subset is a Super Key) | Unique; minimal | A table can have multiple Candidate Keys; every CK is a SK |
| **Primary Key (PK)** | The single Candidate Key chosen by the DBA as the main row identifier | **NOT NULL**, **Unique** | Entity Integrity rule forbids any PK attribute from taking `NULL` |
| **Alternate Key** | Any Candidate Key **not** chosen as the Primary Key | Unique | Often enforced via `UNIQUE` constraint |
| **Foreign Key (FK)** | Attribute(s) in child table referencing PK (or `UNIQUE` key) of parent table | **Duplicates & `NULL` allowed** unless restricted | Enforces **Referential Integrity** (unless `NULL`, value must exist in parent) |
| **Composite / Surrogate Key** | Composite = multi-attribute key; Surrogate = system-generated artificial ID (e.g., `AUTO_INCREMENT`) | PK rules apply | Natural keys can change (e.g., phone number); surrogates remain immutable |

**Referential Integrity Actions on Parent `DELETE` / `UPDATE`**:
- `RESTRICT` / `NO ACTION`: Rejects parent deletion/update if matching child rows exist.
- `CASCADE`: Automatically deletes or updates all referencing child rows when parent is deleted/updated.
- `SET NULL`: Sets child FK column(s) to `NULL` (only valid if child FK allows `NULL`).
- `SET DEFAULT`: Resets child FK column(s) to their column default value.

**Three-Valued Logic (`NULL` Trap)**: In SQL, `NULL` means unknown/missing, not zero or empty string. Comparisons with `NULL` (`col = NULL`, `col <> NULL`) evaluate to **`UNKNOWN`**, not `TRUE`. Always use `IS NULL` or `IS NOT NULL`. In `WHERE`, only `TRUE` passes (`UNKNOWN` is filtered out). Aggregate functions (`SUM`, `AVG`, `COUNT(col)`, `MIN`, `MAX`) ignore `NULL`, whereas `COUNT(*)` counts all rows including `NULL`s.

### 3. Relational Algebra & Relational Calculus

- **Relational Algebra (Procedural — specifies *how* to retrieve)**:
  - **Selection ($\sigma_p(R)$)**: Filters rows horizontally by predicate $p$; degree unchanged, cardinality $\le |R|$.
  - **Projection ($\pi_L(R)$)**: Selects vertical columns $L$ and **eliminates duplicates** (unlike SQL `SELECT` without `DISTINCT`).
  - **Union ($R \cup S$), Intersection ($R \cap S$), Set Difference ($R - S$)**: Require **union compatibility** (same degree and compatible column domains). $R_1 - R_2$ returns tuples in $R_1$ not in $R_2$.
  - **Cartesian Product ($R \times S$)**: Combines every tuple of $R$ with every tuple of $S$; degree $= \text{deg}(R) + \text{deg}(S)$, cardinality $= |R| \times |S|$.
  - **Natural Join ($R \bowtie S$)**: Equijoin on all common-named attributes, keeping only one copy of shared columns; if no common attributes exist, reduces to $R \times S$.
  - **Division ($R(A, B) \div S(B)$)**: Returns tuples in $A$ associated with **every** tuple in $B$ (used for *"all"* queries, e.g., students enrolled in all courses); expressed using $\pi$, $\times$, and $-$.
- **Relational Calculus (Non-procedural / Declarative — specifies *what* to retrieve)**:
  - **Tuple Relational Calculus (TRC)**: $\{t \mid P(t)\}$ where $t$ is a tuple variable; uses existential ($\exists$ = "at least one") and universal ($\forall$ = "for all") quantifiers.
  - **Domain Relational Calculus (DRC)**: $\{\langle x_1, x_2, \dots, x_n \rangle \mid P(x_1, \dots, x_n)\}$ where variables range over attribute domains.
  - **Exam Critical Rule**: Basic TRC/DRC lacks **aggregate functions** (`COUNT`, `SUM`, `AVG`) and **arithmetic grouping**, though it matches relational algebra in expressive power (**Codd's Theorem** for safe expressions).

### 4. Functional Dependencies & Normalization (1NF to BCNF/4NF)

A **Functional Dependency (FD)** $X \to Y$ means that if two tuples agree on attribute set $X$ (the **determinant**), they must agree on $Y$ (the **dependent**). When $P \to Q$ and $Q \to P$, they exhibit **mutual functional dependency** ($P \leftrightarrow Q$).

**Armstrong's Axioms** (sound and complete inference rules):
1. **Reflexivity**: If $Y \subseteq X$, then $X \to Y$ (trivial FD).
2. **Augmentation**: If $X \to Y$, then $XZ \to YZ$.
3. **Transitivity**: If $X \to Y$ and $Y \to Z$, then $X \to Z$.
*(Derived rules: **Union** $\{X \to Y, X \to Z\} \implies X \to YZ$; **Decomposition** $X \to YZ \implies X \to Y, X \to Z$; **Pseudotransitivity** $\{X \to Y, WY \to Z\} \implies WX \to Z$.)*

**Finding Candidate Keys via Attribute Closure ($X^+$)**:
1. Attributes appearing **only on the right-hand side** or **nowhere**? Attributes **never on the RHS** of any FD **must** belong to every Candidate Key (core attributes).
2. Compute core attributes' closure; if equal to all attributes $R$, that core is the **unique Candidate Key**.
3. Otherwise, add attributes one by one to find minimal sets whose closure covers $R$.
4. **Prime Attribute**: Any attribute present in **at least one** Candidate Key. **Non-Prime Attribute**: Not in any Candidate Key.

#### Normal Forms Comparison & Edge Cases

| Normal Form | Formal Condition | Dependency Eliminated | Lossless Join? | Dependency Preserving? | Key Exam Edge Case |
|---|---|---|---|---|---|
| **1NF** | Every attribute domain is **atomic** (indivisible); no repeating groups or nested tables | Multi-valued / composite cells | Yes | Yes | Relational model itself requires at least 1NF |
| **2NF** | In 1NF + **no partial dependency** (no non-prime attribute depends on a *proper subset* of any Candidate Key) | Partial Dependency (`Part of CK -> Non-Prime`) | Yes | Yes | **Automatic 2NF** if every Candidate Key consists of a single attribute! |
| **3NF** | In 2NF + for every non-trivial FD $X \to A$, either **$X$ is a Super Key** OR **$A$ is a Prime Attribute** | Transitive Dependency (`Non-Prime -> Non-Prime`) | Yes | **Always Yes** | Notice the OR clause: `Non-SK -> Prime` is **allowed** in 3NF! |
| **BCNF** | For every non-trivial FD $X \to A$, **$X$ MUST be a Super Key** ("every determinant is a super/candidate key") | Remaining `Prime/Non-SK -> Prime` anomalies | **Always Yes** | **Not always** (trade-off!) | Strictly stronger than 3NF; **classic trap**: 3NF tables with overlapping composite candidate keys fail BCNF |
| **4NF** | In BCNF + no non-trivial **Multivalued Dependencies** ($X \twoheadrightarrow Y$ where $X$ is not a Super Key) | Multivalued Dependency (MVD) | Yes | Not always | Occurs when one key relates to two independent multi-valued attributes |
| **5NF (PJNF)** | Every non-trivial **Join Dependency** is implied by Candidate Keys | Join anomalies in $n$-ary decomposition | Yes | Not always | Needed when a 3-way relation decomposes losslessly into 3 tables, not 2 |

**Lossless Join Test for Binary Decomposition $R = R_1 \cup R_2$**:
Decomposition into $R_1$ and $R_2$ is lossless if and only if $(R_1 \cap R_2) \to R_1$ **OR** $(R_1 \cap R_2) \to R_2$ holds in $F^+$ (i.e., the common attributes form a super key of at least one decomposed table).

```mermaid
flowchart TD
  U["Unnormalized Table"] -->|"Remove repeating groups"| NF1["1NF (Atomic Values)"]
  NF1 -->|"Remove partial dependencies"| NF2["2NF (Full Key Dependency)"]
  NF2 -->|"Remove transitive dependencies"| NF3["3NF (Lossless + Dep-Preserving)"]
  NF3 -->|"Every determinant is a Super Key"| BCNF["BCNF (May Lose Dep-Preservation)"]
  BCNF -->|"Remove multivalued dependencies"| NF4["4NF (No Independent MVDs)"]
```

The normalization flowchart above traces the strict hierarchy from unnormalized tables to Fourth Normal Form, illustrating the exact anomaly removed at each step. Moving from **1NF** through **2NF** and **3NF** eliminates repeating groups, partial dependencies on composite keys, and transitive dependencies among non-prime attributes while preserving both lossless joins and all functional dependencies. Tightening **3NF** into **BCNF** forces every determinant to be a super key—removing overlapping candidate-key anomalies at the potential cost of dependency preservation—before **4NF** removes independent multivalued dependencies.

### 5. Transactions, ACID, Serializability, Concurrency & Recovery

A **Transaction** is a logical unit of database work executing either completely or not at all.

| ACID Property | Meaning | Managed By | Classic Violation Example |
|---|---|---|---|
| **Atomicity** | "All or nothing": partial effects must be rolled back on crash/abort | Transaction / Recovery Manager (Undo logs) | Debit of ₹1000 succeeds, crash prevents Credit of ₹1000 |
| **Consistency** | Transaction moves DB from one valid state (satisfying all constraints) to another | Application logic + DBMS integrity checks | Total sum across accounts changes during internal transfer |
| **Isolation** | Concurrent transactions execute as if running serially without seeing dirty intermediate state | Concurrency Control Manager (Locks/TS) | Dirty read, Lost update, Unrepeatable read, Phantom read |
| **Durability** | Once `COMMIT` succeeds, changes survive power loss or crash permanently | Recovery Manager (Redo logs / WAL) | Committed order lost after immediate server reboot |

```mermaid
flowchart LR
  ACT["Active"] -->|"Final op executed"| PC["Partially Committed"]
  ACT -->|"Error or abort"| FL["Failed"]
  PC -->|"Logs flushed to disk"| COM["Committed"]
  PC -->|"Crash before log flush"| FL
  FL -->|"Rollback changes"| ABT["Aborted"]
```

The transaction state diagram shows the five standard execution states of a DBMS transaction from entry to termination. Execution begins in **Active** and advances to **Partially Committed** once the final operation finishes, entering **Committed** only after recovery logs are safely flushed to stable storage. Any runtime failure or constraint error from either **Active** or **Partially Committed** redirects execution to **Failed** and then **Aborted**, where the recovery manager undoes partial writes to preserve Atomicity.

#### Concurrency Anomalies & Serializability

- **Dirty Read (W-R conflict)**: $T_2$ reads a value written by uncommitted $T_1$, which later aborts.
- **Unrepeatable Read (R-W conflict)**: $T_1$ reads $X$, $T_2$ updates and commits $X$, $T_1$ reads $X$ again and gets a different value.
- **Lost Update (W-W conflict)**: Two transactions read and update the same item; the second overwrites the first's update.
- **Phantom Read**: $T_1$ executes a range query twice; $T_2$ inserts a new matching row in between (solved by predicate/index locking or `SERIALIZABLE` isolation).

**Conflict Equivalence & Precedence Graph**: Two operations conflict if they belong to **different transactions**, access the **same data item**, and **at least one is a Write** (`R-W`, `W-R`, `W-W`; `R-R` never conflicts). Build a directed **Precedence Graph** where edge $T_i \to T_j$ means $T_i$ performs a conflicting operation before $T_j$.
- **Acyclic graph $\iff$ Conflict Serializable (CSR)**; any topological sort gives an equivalent serial schedule.
- **View Serializable (VSR)**: Every CSR schedule is VSR ($\text{CSR} \subset \text{VSR}$). Schedules that are VSR but **not** CSR always contain a **Blind Write** (a transaction writes an item without reading it first).
- **Recoverability Hierarchy**: $\text{Strict} \subset \text{Cascadeless (ACA)} \subset \text{Recoverable}$.
  - *Recoverable*: If $T_j$ reads a value written by $T_i$, $T_i$ commits before $T_j$ commits.
  - *Cascadeless (ACA)*: $T_j$ only reads values already **committed** by $T_i$ (prevents cascading aborts).
  - *Strict*: $T_j$ neither reads nor writes a value written by $T_i$ until $T_i$ commits or aborts (makes physical Undo trivial).

#### Concurrency Control Protocols: 2PL vs Timestamp Ordering

| Protocol | Mechanism | Conflict Serializable? | Cascadeless / Strict? | Deadlock Free? | Starvation Free? |
|---|---|---|---|---|---|
| **Basic 2PL** | Growing phase (acquire locks only) $\to$ Shrinking phase (release locks only) | Yes | No (can cascade-abort) | **No** (deadlocks possible) | No |
| **Strict 2PL** | Basic 2PL + hold all **Exclusive (`X`) locks** until `COMMIT`/`ABORT` | Yes | **Yes (Strict)** | **No** (deadlocks possible) | No |
| **Rigorous 2PL** | Hold **both `S` and `X` locks** until `COMMIT`/`ABORT` | Yes | **Yes (Strict)** | **No** (deadlocks possible) | No |
| **Timestamp Ordering (BTO)** | Assign unique $TS(T_i)$ at start; track $RTS(Q)$ & $WTS(Q)$; abort conflicting out-of-order ops | Yes | No (unless delayed commit) | **Yes (No locks = No deadlock!)** | No (cyclic restarts possible) |
| **Thomas Write Rule** | Modifies BTO: if $TS(T_i) < WTS(Q)$ and $TS(T_i) \ge RTS(Q)$, **ignore obsolete write** instead of aborting | View Serializable (not always CSR) | No | **Yes** | Better than BTO |

**Lock Compatibility Matrix**: Two **`S` (Shared / Read) locks are compatible** (multiple readers allowed concurrently); **`X` (Exclusive / Write) lock conflicts with both `S` and `X`**.
**Deadlock Prevention using Timestamps**:
- **Wait-Die (Non-preemptive)**: Older transaction ($TS_{\text{old}} < TS_{\text{young}}$) **waits** for younger; younger **dies** (aborts and restarts with **same original timestamp**).
- **Wound-Wait (Preemptive)**: Older transaction **wounds** (aborts) younger and takes the lock; younger **waits** for older.

**Recovery & Indexing Essentials**:
- **Write-Ahead Logging (WAL)**: Log record must hit stable disk storage *before* the modified dirty data page is flushed, and all log records up to commit must be flushed before `COMMIT` returns.
- **Deferred Update**: Writes only to logs during execution, updates DB after commit (**NO-UNDO / REDO**).
- **Immediate Update**: May modify DB pages before commit (**UNDO / REDO**).
- **B-Tree vs B+ Tree**: In a **B-Tree**, search keys and record pointers live in both internal and leaf nodes (fewer keys per internal block, variable search length). In a **B+ Tree**, **all record pointers reside exclusively in leaf nodes**, leaves are linked sequentially (fast `BETWEEN` range scans), and internal nodes store only routing keys (higher fan-out, shallower height).

### 6. SQL Command Reference, Edge Cases & Data Warehousing

| SQL Sub-Language | Commands | Rollback Behaviour (Standard / MySQL & Oracle) | Key Exam Notes |
|---|---|---|---|
| **DDL** (Data Definition) | `CREATE`, `ALTER`, `DROP`, `TRUNCATE`, `RENAME` | **Implicit auto-commit** in MySQL & Oracle (cannot `ROLLBACK` after `DROP`/`TRUNCATE` there; note SQL Server & PostgreSQL allow transactional DDL inside explicit `BEGIN` blocks) | `TRUNCATE` deletes all rows, keeps schema, resets `AUTO_INCREMENT`, skips row triggers, much faster than `DELETE` |
| **DML** (Data Manipulation) | `SELECT`, `INSERT`, `UPDATE`, `DELETE`, `MERGE` | **Rollback-able** before `COMMIT` | `DELETE` supports `WHERE`, fires triggers, logs every row |
| **DCL** (Data Control) | `GRANT`, `REVOKE` | Auto-committed in most RDBMS | Controls user/role privileges |
| **TCL** (Transaction Control) | `COMMIT`, `ROLLBACK`, `SAVEPOINT`, `SET TRANSACTION` | Manages transaction boundaries | `ROLLBACK TO S1` undoes changes *after* `S1`; prior changes remain active until `COMMIT` |

**Logical Execution Order vs Written Order**:
Written: `SELECT -> FROM -> JOIN -> WHERE -> GROUP BY -> HAVING -> ORDER BY -> LIMIT`
Evaluated: **`FROM / JOIN` $\to$ `WHERE` $\to$ `GROUP BY` $\to$ `HAVING` $\to$ `SELECT` $\to$ `DISTINCT` $\to$ `ORDER BY` $\to$ `LIMIT / OFFSET`**.
- Because `WHERE` executes *before* `GROUP BY`, `WHERE` filters individual rows and **cannot contain aggregate functions**; `HAVING` executes *after* `GROUP BY` and filters groups.
- Column aliases defined in `SELECT` can be used in `ORDER BY`, not in `WHERE` (in standard SQL).

**Joins & Set Operators**:
- `INNER JOIN`: Only matching rows. `LEFT / RIGHT / FULL OUTER JOIN`: Preserves unmatched rows from left / right / both tables padded with `NULL`. `CROSS JOIN`: Cartesian product. `SELF JOIN`: Table joined to itself using aliases. `NATURAL JOIN`: Implicitly equates **all columns sharing the exact same name** across both tables.
- Set operators require equal column count and compatible types: `UNION` removes duplicates (slower), `UNION ALL` retains duplicates (faster), `INTERSECT` returns common rows, **`EXCEPT` (SQL Server/PostgreSQL) / `MINUS` (Oracle)** returns rows in first query absent in second ($R_1 - R_2$).
- **SQL Idioms Tested in IBPS SO IT**:
  - **Nth highest salary** (MySQL): `SELECT Salary FROM Employees ORDER BY Salary DESC LIMIT n-1, 1;` (zero-based offset `n-1`, count `1`).
  - **String position (`INSTR`)**: 1-based indexing for first character; returns **`0`** if substring is not found.
  - **Window Functions**: `OVER (PARTITION BY dept ORDER BY sal DESC)` aggregates across groups **without collapsing rows** (`ROW_NUMBER()` unique `1,2,3,4`; `RANK()` gaps `1,2,2,4`; `DENSE_RANK()` no gaps `1,2,2,3`).
  - **Triggers**: `CREATE TRIGGER name BEFORE INSERT ON Employee FOR EACH ROW ...`
  - **Views & Cursors**: Virtual saved queries (`CREATE VIEW`); **Cursors** process query results row-by-row via `DECLARE -> OPEN -> FETCH -> CLOSE`.

**Data Warehousing & NoSQL Quick Map** (see [[Banking Technology and Emerging IT]] for enterprise DW/BI):
- **Star Schema**: One central Fact table linked to denormalized Dimension tables (faster joins). **Snowflake Schema**: Normalized sub-dimensions (less redundancy, more joins). **Fact Constellation (Galaxy)**: Multiple fact tables sharing common dimension tables.
- **OLAP Operations**: **Roll-up** (aggregate up hierarchy), **Drill-down** (detail down), **Slice** (fix one dimension to extract a sub-cube), **Dice** (range selection on $\ge 2$ dimensions), **Pivot** (rotate axes). A **Cuboid** represents a summarized slice/view of the multidimensional data cube.
- **NoSQL Families**: **Document** (MongoDB — supports replication for high availability & sharding for horizontal scale), **Key-Value** (Redis), **Column-Family / Wide-Column** (Apache Cassandra, HBase), **Graph** (Neo4j).

## Mnemonics

- **ACID Responsibility**: **A**ll-or-none (**A**tomicity = Undo Log), **C**onstraints (**C**onsistency = Rules), **I**ndependent (**I**solation = Locks/TS), **D**isk-safe (**D**urability = Redo Log).
- **Normal Forms**: *"The **Key** (1NF atomic), the **Whole Key** (2NF no partial), and **Nothing But the Key** (3NF no transitive), **So Help Me Codd** (BCNF every determinant is a super key)."*
- **SQL Logical Evaluation**: **F**irst **J**oin **W**ith **G**roups **H**aving **S**elected **D**istinct **O**rder **L**imits (`FROM -> JOIN -> WHERE -> GROUP BY -> HAVING -> SELECT -> DISTINCT -> ORDER BY -> LIMIT`).
- **Wait-Die vs Wound-Wait**: **Wait-Die** = Old **waits**, Young **dies** (non-preemptive); **Wound-Wait** = Old **wounds** (kills young), Young **waits** (preemptive).
- **Timestamp vs 2PL**: **T**imestamp = **T**ime-ordered, **T**otally deadlock-free; **2PL** = **L**ocks can **L**ock-up (deadlock).

## Related notes

- [[Data Structures and Algorithms]]
- [[Information Security and Cryptography]]
- [[Web Technologies and Server Stack]]
- [[Banking Technology and Emerging IT]]
- [[Computer Fundamentals Hardware and Memory]]
- [[MS Office Suite Word Excel PowerPoint]]
- [[Networking Internet Ports and Cyber Hygiene]]
- [[Reading Comprehension and Cloze Test]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (IBPS SO IT Mains 2025, 09 Nov 2025 — `IBPS_SO_IT_Mains_2025_Adda.pdf` Q43 & `IBPS_SO_IT_PYP_2025_ixamBee.pdf` Q9; hub: https://www.bankersadda.com/ibps-so-previous-year-question-paper/)**:
  *Q: "In BCNF, what should be true about the determinant in every functional dependency?"*
  Options: (a) Determinant can be any attribute (b) Determinant must be a primary key (c) Determinant must be a candidate key (d) Determinant must be a foreign key (e) Determinant can be a composite key or atomic key.
  **Answer: (c)** *(Exam note: Formally, every determinant of a non-trivial FD in BCNF must be a **super key**, and among the given options candidate key is the minimal super key tested).*
- **PYQ (IBPS SO IT Mains 2024, 14 Dec 2024 — `IBPS_SO_IT_Mains_2024_Adda.pdf` Q56)**:
  *Q: "Consider the relation: R(Roll_No, Student_ID, Course_ID) with the following functional dependencies: {Roll_No, Course_ID} -> {Student_ID}; {Student_ID, Course_ID} -> {Roll_No}; Student_ID -> Roll_No. The above dependencies completely describe all functional dependencies of the relation. Identify the highest normal form satisfied by the relation."*
  Options: (a) First Normal Form (b) Second Normal Form (c) Third Normal Form (d) Boyce-Codd Normal Form (e) Fourth Normal Form.
  **Answer: (c) Third Normal Form**. Candidate keys are `{Roll_No, Course_ID}` and `{Student_ID, Course_ID}`, so `Roll_No` is a **prime attribute**. Thus `Student_ID -> Roll_No` satisfies 3NF (RHS is prime) but fails BCNF (`Student_ID` is not a super key).
- **PYQ (IBPS SO IT Mains 2025, 09 Nov 2025 — `IBPS_SO_IT_Mains_2025_Adda.pdf` Q44 & Q50)**:
  - Q44: *"A bank account starts with a balance of 1500. A transaction begins, a SAVEPOINT is set, 100 is added to the account, then a ROLLBACK TO SAVEPOINT is performed, and finally a COMMIT is issued. What is the final account balance?"* $\to$ **Answer: (c) Account remains same (1500)**.
  - Q50: *"Which concurrency control protocol prevents deadlock and ensures serializability?"* $\to$ **Answer: (c) Timestamp ordering protocol**.
- **PYQ (IBPS SO IT Mains 2024, 14 Dec 2024 — `IBPS_SO_IT_Mains_2024_Adda.pdf` Q51, Q53, Q58)**:
  - Q51: MySQL query for $n$-th highest salary $\to$ `SELECT SALARY FROM Employees ORDER BY SALARY DESC LIMIT n-1, 1;` **Answer: (d)**.
  - Q53: `INSTR()` starting index and not-found return value $\to$ **Starts from 1; returns 0 if not found** **Answer: (e)**.
  - Q58: Incorrect statement regarding `DROP` and `TRUNCATE` $\to$ *"TRUNCATE can always be reversed using ROLLBACK regardless of the DBMS implementation."* **Answer: (d)**.
- **Expected (inspired by https://thevictorykey.com/rrb-so-it/professional-knowledge-questions & https://www.oliveboard.in/ibps-rrb-it-officer-syllabus/)**:
  *Q: Given schedule $S: R_1(X), W_2(X), W_1(X), R_2(Y), W_2(Y)$ over items $X$ and $Y$, which statement is true?*
  (a) Conflict serializable as $T_1 \to T_2$ (b) Conflict serializable as $T_2 \to T_1$ (c) Not conflict serializable, and not view serializable (d) Not conflict serializable, but view serializable (e) Cascadeless and strict.
  **Answer: (c)**. Edges: $R_1(X) \to W_2(X)$ gives $T_1 \to T_2$, and $W_2(X) \to W_1(X)$ gives $T_2 \to T_1$ (cycle $\implies$ not CSR). Because $T_1$ reads $X$ before $W_2(X)$ and $W_1(X)$ is final write, $T_1$ must precede $T_2$ for initial read and follow $T_2$ for final write — also impossible in VSR.
- **Expected (inspired by https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus)**:
  *Q: A table `Branch(IFSC, BranchName, City)` has 5 rows where `City` values are `('Pune', 'Delhi', NULL, 'Pune', NULL)`. What do `SELECT COUNT(*)` and `SELECT COUNT(DISTINCT City)` return respectively?*
  (a) 5, 3 (b) 5, 2 (c) 3, 2 (d) 5, 4 (e) 3, 3.
  **Answer: (b) 5, 2**. `COUNT(*)` counts all 5 rows including `NULL`s; `COUNT(DISTINCT City)` ignores `NULL`s and counts unique non-null values (`Pune`, `Delhi`).

> [!summary] Quick revision
> - **BCNF vs 3NF**: 3NF allows $X \to A$ if $A$ is prime; BCNF strictly requires $X$ to be a **super key** (every determinant is a candidate/super key). BCNF guarantees lossless join, **not** always dependency preservation.
> - **Lossless Binary Split**: $R_1, R_2$ is lossless iff $(R_1 \cap R_2) \to R_1$ or $(R_1 \cap R_2) \to R_2$.
> - **ACID**: Partial debit without credit breaks **Atomicity**; uncommitted read breaks **Isolation**.
> - **Concurrency**: **Strict 2PL** prevents cascading aborts (holds `X`-locks till commit) but still suffers **deadlocks**. **Timestamp Ordering** is **deadlock-free**.
> - **Conflict vs View Serializability**: Acyclic precedence graph $\iff$ CSR; $\text{CSR} \subset \text{VSR}$ (gap bridged by blind writes).
> - **SQL Traps**: `WHERE` filters rows (no aggregates), `HAVING` filters groups; `TRUNCATE` auto-commits in MySQL/Oracle; `COUNT(col)` ignores `NULL`; `EXCEPT` (or `MINUS`) computes $R_1 - R_2$.
> - **Indexing**: **B+ Tree** stores data pointers **only in leaf nodes** linked as a doubly linked list, maximizing internal fan-out and range-query speed.
> - **DW & NoSQL**: Multiple fact tables sharing dimensions = **Fact Constellation**; **Slice** fixes one dimension; **Cassandra** = Column-family NoSQL; **MongoDB** = Document NoSQL (Replication for HA).
