---
title: Web Technologies and Server Stack
syllabus_refs: [P1-1.8]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources: [https://www.ibps.in/wp-content/uploads/CRP-RRBs-XV-notification_Revised.pdf, https://www.bankersadda.com/ibps-so-previous-year-question-paper/, https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus, https://www.oliveboard.in/blog/ibps-rrb-it-officer-quiz/, https://www.adda247.com/jobs/ibps-rrb-previous-year-question-paper/]
priority: normal
---

# Web Technologies and Server Stack

> [!exam-focus]
> **How this topic is tested**: Web Technologies and the Server Stack contribute roughly **3–5 questions out of 40** in Professional Knowledge (*estimate, derived from 2022–2025 IBPS SO IT Mains PYQs and RRB PO Mains 2025*). IBPS CRP-RRBs-XV Notification Clause B.VI specifically cites **`ASP, PHP, C++, Java, VB, VC, OCP`** as desirable competencies. Questions regularly test JavaScript quirks (`typeof null`, `parseInt` coercion), HTML5 tags (`<template>`, `<meta>`, `<table>`), CSS layout/stacking (`z-index`), HTTP status codes & REST methods, PHP introspection (`var_dump()`), and SSO/Auth (`OAuth 2.0`, JWT).

## Core explanation

### 1. HTML5, CSS3, and Client-Side Storage

- **HTML5 Semantic Tags & Key Elements**: Semantic tags (`<header>`, `<nav>`, `<main>`, `<article>`, `<section>`, `<aside>`, `<footer>`) improve accessibility and SEO over generic `<div>` blocks.
  - **`<template>`**: Holds reusable client-side HTML fragments that remain **hidden and unrendered on initial page load** until cloned and inserted by JavaScript (tested in IBPS SO IT 2025).
  - **`<meta>`**: Provides metadata in `<head>` (charset, viewport, SEO descriptions) enabling search engines to index and interpret pages.
  - **`<table>`**: Defines tabular layouts (`<thead>`, `<tbody>`, `<tr>`, `<th>`, `<td>`).
  - **HTML5 Media & Graphics**: `<canvas>` (pixel-based immediate-mode 2D/WebGL drawing via JS) vs `<svg>` (DOM-based scalable vector graphics).
- **Client-Side Storage Comparison**:
  - **Cookies**: Max ~4 KB, sent automatically in every HTTP `Cookie` header to the server; supports `HttpOnly` (blocks JS `document.cookie` to mitigate XSS theft), `Secure` (HTTPS only), and `SameSite` (mitigates CSRF).
  - **`localStorage`**: ~5–10 MB per origin, persists across browser restarts, never sent automatically with HTTP requests.
  - **`sessionStorage`**: ~5 MB per origin, scoped strictly to a single browser tab/session.
- **CSS3 Selectors, Box Model, Flexbox/Grid, and `z-index`**:
  - **Specificity Order**: Inline `style=""` (1000) > ID `#id` (100) > Class `.cls` / Attribute `[type]` / Pseudo-class `:hover` (10) > Element `div` / Pseudo-element `::before` (1).
  - **Box Model**: Inner `content` → `padding` → `border` → `margin`. By default (`content-box`), `width` covers only content; setting `box-sizing: border-box` includes `padding` and `border` inside `width`.
  - **Layout**: **Flexbox** (`display: flex`) handles 1-dimensional axis alignment; **CSS Grid** (`display: grid`) controls 2-dimensional rows and columns simultaneously.
  - **Positioning & `z-index`**: Positioned elements (`relative`, `absolute`, `fixed`, `sticky` — NOT `static`) obey **`z-index`**, which determines stacking order along the **z-axis** (front-to-back overlap).

### 2. JavaScript Fundamentals, DOM, and Async Execution

- **Declarations (`var` vs `let` vs `const`)**: `var` is function-scoped and hoisted with value `undefined`; `let` and `const` are block-scoped (`{}`) and sit in the Temporal Dead Zone (TDZ) until initialized (`const` prevents binding reassignment, though object properties remain mutable).
- **Types & Coercion Traps**:
  - Seven primitives (`string`, `number`, `bigint`, `boolean`, `undefined`, `symbol`, `null`) plus `object`.
  - **Classic IBPS JS Bug**: `typeof null` returns **`"object"`** (a historic legacy behavior kept for backward compatibility, even though `null` is primitive).
  - **Operator Overloading Coercion**: `+` triggers string concatenation as soon as either operand is a string: `parseInt("10.5") + parseInt("5.7") + "2"` evaluates left-to-right as `10 + 5` = `15`, then `15 + "2"` = **`"152"`**! Compare `===` (strict equality, no coercion) vs `==` (abstract coercion).
- **DOM Event Flow & Closures**:
  - **Event Propagation**: Travels top-down in **Capturing phase** (`window` → target), hits **Target phase**, then bubbles bottom-up in **Bubbling phase** (`target` → `window`). Controlled via `event.stopPropagation()` and `event.preventDefault()`.
  - **Closure**: An inner function retains lexical access to its outer function's variables even after the outer function returns.
  - **Asynchronous JS (Event Loop)**: JS runs single-threaded on a **Call Stack**; `Promise` callbacks and `async/await` continuations enter the high-priority **Microtask Queue**, which drains completely before the next **Macrotask** (`setTimeout`, DOM I/O) executes.
- **Regular Expressions**: `^` anchors start of string, `$` anchors end, `[cb]` matches `'c'` or `'b'`, `+` matches 1 or more, `*` matches 0 or more. Thus `^[cb]at$` matches `"cat"` and `"bat"`, rejecting `"at"`.

### 3. XML, JSON, HTTP/REST, and Web Authentication

| Feature | XML | JSON |
|---|---|---|
| **Syntax** | Verbose opening/closing tags (`<id>1</id>`) | Compact key-value pairs (`{"id": 1}`) |
| **Validation** | **Well-formed** (strict syntax, single root, closed tags) vs **Valid** (conforms to **DTD** or **XSD** schema) | JSON Schema (not built into syntax); strings require double quotes, no trailing commas |
| **Protocol fit** | **SOAP** (XML envelope, WSDL contract, strict enterprise typing) | **REST** (stateless resources, lightweight browser/mobile APIs) |

#### HTTP Methods, Idempotency, and Status Codes

An HTTP method is **Safe** if it does not alter server state, and **Idempotent** if repeating the identical request $N$ times leaves the server in the same state as calling it once.

| Method | CRUD Action | Safe? | Idempotent? | Typical Status Codes |
|---|---|---|---|---|
| `GET` | Read resource | Yes | Yes | `200 OK`, `304 Not Modified`, `404 Not Found` |
| `POST` | Create / trigger action | No | **No** | `201 Created`, `400 Bad Request` |
| `PUT` | Full replace / upsert | No | Yes | `200 OK`, `204 No Content` |
| `PATCH` | Partial update | No | Not guaranteed | `200 OK`, `204 No Content` |
| `DELETE` | Remove resource | No | Yes | `200 OK`, `204 No Content` |

- **Status Code Families**: `1xx` Informational (`101 Switching Protocols`); `2xx` Success (`200 OK`, `201 Created`, `204 No Content`); `3xx` Redirection (`301 Moved Permanently`, `302 Found`); `4xx` Client Error (`400 Bad Request`, `401 Unauthorized` [missing/invalid auth], `403 Forbidden` [authenticated but unauthorized], `404 Not Found`, `429 Too Many Requests`); `5xx` Server Error (**`500 Internal Server Error`**, `502 Bad Gateway`, `503 Service Unavailable`, `504 Gateway Timeout`).
- **Cookies vs Sessions vs JWT & OAuth 2.0**: Server-side **Sessions** store user state in server RAM/Redis keyed by a Session ID cookie (easy to revoke, requires server state); **JWT (JSON Web Token)** stores signed claims client-side in `Header.Payload.Signature` (stateless, Base64URL-encoded — NOT encrypted unless JWE); **OAuth 2.0** is an open authorization framework enabling delegated token-based access and **Single Sign-On (SSO)** without sharing user passwords.

```mermaid
sequenceDiagram
  participant B as "Browser Client"
  participant W as "Web Server (PHP / ASP.NET)"
  participant DB as "Database (OCP / SQL)"
  B->>W: "HTTP GET / POST + Cookie or JWT"
  W->>W: "Verify Session or OAuth 2.0 Token"
  W->>DB: "Execute Parameterized SQL Query"
  DB-->>W: "Return Result Set"
  W-->>B: "200 OK (HTML / JSON) or 500 Server Error"
```

The sequence diagram traces a dynamic server-side web request across client, application tier, and database. Unlike static pages served directly from disk, the server validates session cookies or bearer tokens, executes server-side logic (such as PHP or ASP.NET) against the relational database, and returns rendered HTML or JSON alongside standard HTTP status codes (`200`, `401`, `403`, `500`).

### 4. Desirable Server Stack in Notification Clause B.VI (`ASP, PHP, VB, VC, OCP`)

- **ASP and ASP.NET**:
  - **Classic ASP (Active Server Pages)**: Microsoft server-side script engine using `<% ... %>` delimiters with VBScript or JScript.
  - **ASP.NET (Web Forms / MVC / Core)**: Compiled onto the **.NET CLR**. Web Forms runs a deterministic Page Lifecycle (`Page_Init` → `LoadViewState` → `Page_Load` → `PostBack Event` → `Page_PreRender` → `Render` → `Unload`); ASP.NET MVC separates **Model** (business/data), **View** (Razor `.cshtml`), and **Controller** (routing/actions). State objects include `ViewState` (hidden form field), `Session` (per-user server memory), and `Application` (global server-wide).
- **PHP (Hypertext Preprocessor)**:
  - Open-source server-side scripting embedded in HTML (`<?php ... ?>`); variables start with `$`.
  - **Key Superglobals**: `$_GET`, `$_POST`, `$_REQUEST`, `$_SESSION`, `$_COOKIE`, `$_FILES`, `$_SERVER`.
  - **Exam Functions & Traps**:
    - **`var_dump($var)`**: Dumps structured debugging details including **data type, value, and string/array length**.
    - `echo` (language construct, no return value, accepts multiple args) vs `print` (returns `1`).
    - `include` (emits a warning and continues if file missing) vs **`require`** (emits a **fatal error** and halts execution).
    - `==` (loose comparison with type juggling) vs `===` (strict value AND type check).
- **VB (Visual Basic) and VC (Visual C++)**:
  - **Visual Basic (VB6 / VB.NET)**: Event-driven Rapid Application Development (RAD) model using forms, controls, event handlers (`Button_Click`, `Form_Load`), and ADO/ADO.NET data access.
  - **Visual C++ (VC / MSVC)**: Microsoft's C/C++ IDE and native compiler toolchain supporting Win32 APIs, COM, and **MFC (Microsoft Foundation Classes)** for desktop banking terminals and high-throughput middleware.
- **OCP (Oracle Certified Professional — Oracle Database Core)**:
  - **Instance Architecture**: Memory structures **SGA** (System Global Area — shared `Database Buffer Cache`, `Shared Pool`, `Redo Log Buffer`) + **PGA** (Program Global Area — private per server process) + Mandatory Background Processes (**`DBWn`** writes dirty buffers to datafiles, **`LGWR`** flushes redo log buffer on `COMMIT`, **`CKPT`** updates headers, **`SMON`** crash recovery, **`PMON`** cleans failed user processes).
  - **Logical vs Physical Storage**: Database → **Tablespaces** → Segments → Extents → Oracle Blocks, mapped physically to Datafiles (`.dbf`), Control Files, and Online Redo Logs.
  - **Oracle SQL Specifics**: **`MINUS`** (equivalent to standard SQL `EXCEPT` for set difference $R_1 - R_2$), **`DUAL`** dummy one-row table (`SELECT SYSDATE FROM DUAL`), **`ROWID`** (physical row address) vs **`ROWNUM`** (sequential pseudo-column assigned before `ORDER BY`), and `INSTR(str, sub)` (1-based index, returns `0` if not found).

## Mnemonics

- **`POST` vs Put/Get/Delete**: **P**OST is **P**roducing new items (`201 Created`) so it is **NOT idempotent**; `GET`, `PUT`, `DELETE` are idempotent.
- **ASP.NET Lifecycle ("I Love PostBacks Producing Renders Until Unload")**: **I**nit → **L**oad → **P**ostBack Events → **P**reRender → **R**ender → **U**nload.
- **Oracle Background 5 ("D-L-C-S-P")**: **D**BWn (Datafiles), **L**GWR (Logs on COMMIT), **C**KPT (Checkpoints), **S**MON (System crash recovery), **P**MON (Process cleanup).
- **`require` vs `include` in PHP**: **`require`** is **R**equired → Fatal error if missing; **`include`** → Warning only.

## Related notes

- [[Programming in C and OOPs]]
- [[DBMS and SQL Fundamentals]]
- [[Data Communication and Computer Networks]]
- [[Information Security and Cryptography]]
- [[Networking Internet Ports and Cyber Hygiene]]
- [[Software Engineering and Testing]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (`2025`, IBPS SO IT Mains, Q1, Q3, Q6, Q21, Q38 / Adda247 & ixamBee 2025 PDFs)**: In JavaScript, `typeof null` returns **`object`**; `<template>` holds reusable hidden HTML NOT rendered immediately on page load; `parseInt("10.5") + parseInt("5.7") + "2"` outputs **`"152"`**; `^[cb]at$` matches `"cat"` and `"bat"` without matching `"at"`; HTTP **`500`** represents Internal Server Error. Source: [IBPS SO IT PYQs](https://www.bankersadda.com/ibps-so-previous-year-question-paper/).
- **PYQ (`2025`, RRB PO Mains, Q21 & Q30 / Adda247 2025 PDF)**: Which HTML elements help search engines interpret and index page content (`<meta>` tags), and what defines a dynamic website (updates content based on user interaction)? Source: [IBPS RRB PYQs](https://www.adda247.com/jobs/ibps-rrb-previous-year-question-paper/).
- **PYQ (`2024`, IBPS SO IT Mains, Q60 / Adda247 2024 PDF)**: Which authorization framework enables delegated token-based access and Single Sign-On in modern web apps (`OAuth 2.0`)? Source: [IBPS SO IT PYQs](https://www.bankersadda.com/ibps-so-previous-year-question-paper/).
- **PYQ (`2023`, IBPS SO IT Mains, Q28 & Q53 / Adda247 2023 PDF)**: Which CSS property controls element stacking order along the z-axis (`z-index`), and what does PHP `var_dump()` do (dumps type and value of variables)? Source: [IBPS SO IT PYQs](https://www.bankersadda.com/ibps-so-previous-year-question-paper/).
- **PYQ (`2022`, IBPS SO IT Mains, Q10 & Q20 / Adda247 2022 PDF)**: Which HTML tag creates a table (`<table>`), and which protocol is NOT part of the HTTP/HTTPS family (`FTP`)? Source: [IBPS SO IT PYQs](https://www.bankersadda.com/ibps-so-previous-year-question-paper/).
- **Expected (`P1-1.8`, source: https://www.ibps.in/wp-content/uploads/CRP-RRBs-XV-notification_Revised.pdf)**: Identify which HTTP methods are idempotent (`GET`, `PUT`, `DELETE`) vs non-idempotent (`POST`), and distinguish PHP `require` (fatal error) from `include` (warning) or Oracle `LGWR` (flushes redo log on `COMMIT`) from `DBWn`.

> [!summary] Quick revision
> - **`<template>`** stores unrendered reusable HTML until cloned via JS; **`<meta>`** aids search-engine indexing.
> - **JS Traps**: `typeof null === "object"`, `parseInt("10.5") + parseInt("5.7") + "2" === "152"`, Promises run in the Microtask Queue before `setTimeout`.
> - **CSS `z-index`** controls z-axis stacking on positioned elements; `box-sizing: border-box` keeps padding/border inside `width`.
> - **XML** is valid when conforming to a **DTD/XSD**; **REST** prefers JSON over HTTP verbs (`GET/PUT/DELETE` idempotent; `POST` non-idempotent).
> - **HTTP Codes**: `200` OK, `301` Permanent Redirect, `401` Unauthorized, `403` Forbidden, `404` Not Found, `500` Internal Server Error, `503` Service Unavailable.
> - **Notification Stack**: **ASP.NET** (`Init→Load→PostBack→PreRender→Render`), **PHP** (`var_dump()` prints type+value; `require` throws fatal error), **Oracle OCP** (`SGA/PGA`, `LGWR`/`DBWn`, `MINUS`).
