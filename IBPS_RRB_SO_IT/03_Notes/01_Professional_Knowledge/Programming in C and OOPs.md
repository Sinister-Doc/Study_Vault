---
title: Programming in C and OOPs
syllabus_refs: [P1-1.6]
syllabus_refs_partial: []
last_verified: 2026-12-17
sources: [https://www.ibps.in/wp-content/uploads/CRP-RRBs-XV-notification_Revised.pdf, https://www.bankersadda.com/ibps-so-previous-year-question-paper/, https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus, https://www.oliveboard.in/blog/ibps-rrb-it-officer-quiz/, https://thevictorykey.com/rrb-so-it]
priority: high
---

# Programming in C and OOPs

> [!exam-focus]
> **How this topic is tested**: Programming & Object-Oriented Programming (OOP) accounts for roughly **4–6 questions out of 40** in Professional Knowledge (*estimate, derived from 2022–2025 IBPS SO IT Mains PYQs and the 2025 topic distribution*). IBPS CRP-RRBs-XV Notification Clause B.VI also explicitly names **C++ and Java** (alongside VC, ASP, PHP, VB, OCP) as desirable skills. Expect code-output traps (undefined behavior in C, Python string/tuple slicing, Java binding/exceptions), C memory/file-I/O APIs, and conceptual OOP distinctions (Encapsulation vs Abstraction, Composition vs Aggregation, Metaspace vs PermGen).

## Core explanation

### 1. C Programming Fundamentals and Memory Model

C is a middle-level procedural language with 32 reserved keywords in ANSI C (`auto`, `break`, `case`, `char`, `const`, `continue`, `default`, `do`, `double`, `else`, `enum`, `extern`, `float`, `for`, `goto`, `if`, `int`, `long`, `register`, `return`, `short`, `signed`, `sizeof`, `static`, `struct`, `switch`, `typedef`, `union`, `unsigned`, `void`, `volatile`, `while`). A frequent exam trap is assuming `string` is a built-in type in C: **C has no native `string` primitive**—strings are stored as `char` arrays terminated by the null character `'\0'`. Similarly, mathematical functions like `sqrt()` live in `<math.h>`, not `<stdio.h>`.

#### Storage Classes in C

| Storage Class | Keyword | Storage Location | Default Initial Value | Scope | Lifetime |
|---|---|---|---|---|---|
| **Automatic** | `auto` | Stack (RAM) | Garbage (indeterminate) | Local to block | Until block exits |
| **Register** | `register` | CPU Register (hint) | Garbage (indeterminate) | Local to block | Until block exits |
| **Static (Local)** | `static` | Data / BSS segment | `0` | Local to block | Entire program run |
| **Static (Global)** | `static` | Data / BSS segment | `0` | Current file (internal linkage) | Entire program run |
| **External** | `extern` | Data / BSS segment | `0` | Global across files | Entire program run |

Note that taking the address (`&var`) of a `register` variable is illegal in C because registers have no RAM memory addresses.

#### Format Specifiers, Operators, Precedence, and Undefined Behavior

Common `printf`/`scanf` format specifiers include `%d` / `%i` (signed `int`), `%u` (unsigned `int`), `%ld` (`long`), `%f` (`float`), `%lf` (`double` in `scanf`), `%c` (`char`), `%s` (C-string), `%o` (octal), `%x` (hexadecimal), and `%p` (`void*` pointer address).

Operator precedence descends from **Postfix** (`()`, `[]`, `->`, `.`, `x++` — highest, left-to-right), **Unary** (`++x`, `--x`, `*`, `&`, `!`, `~`, `sizeof` — right-to-left), **Multiplicative** (`*`, `/`, `%`), **Additive** (`+`, `-`), **Bitwise Shifts** (`<<`, `>>`), **Relational** (`<`, `<=`, `>`, `>=`), **Equality** (`==`, `!=`), **Bitwise** (`&`, `^`, `|`), **Logical** (`&&` before `||`, short-circuit evaluated), **Ternary / Conditional** (`?:`, right-to-left), **Assignment** (`=`, `+=`, right-to-left), down to **Comma** (`,`, lowest).

- **Undefined Behavior Trap**: Modifying the same scalar variable more than once between two sequence points (for example, `printf("%d %d", x++, ++x);`) invokes **Undefined Behavior** in C—the standard does not mandate left-to-right argument evaluation.
- **Control Flow**: `break` exits the enclosing loop or `switch` statement (omitting `break` in `switch` causes fall-through); `continue` skips the remainder of the current loop iteration and evaluates the next iteration condition.

### 2. Pointers, Structures vs Unions, Dynamic Memory, File I/O, and Preprocessor

Pointers hold memory addresses and enable call-by-reference, dynamic structures, and array traversal (`arr[i]` is identical to `*(arr + i)`).

- **Valid Pointer Arithmetic**: Adding or subtracting an integer (`p + n` advances by `n * sizeof(*p)` bytes), subtracting two pointers into the same array (`p2 - p1` yields element count difference), and relational comparisons (`p1 < p2`).
- **Invalid Pointer Operations**: Adding two pointers (`p1 + p2`), multiplying, dividing, modulus, or bitwise operations on pointers are compile-time errors.
- **Special Pointer States**:
  - `NULL` pointer: Explicitly points to nothing (`0` / `(void*)0`); dereferencing causes undefined behavior / segmentation fault.
  - `void*` (Generic pointer): Can store any data pointer address without a cast, but **cannot be dereferenced or incremented directly** without casting to a concrete type first.
  - **Dangling pointer**: Points to memory that has already been freed (`free(p)`) or gone out of stack scope; fix by setting `p = NULL` after `free(p)`.
  - **Wild pointer**: An uninitialized local pointer holding a garbage address.
  - **Function pointer**: Stores code address, e.g., `int (*fp)(int, int) = add;`, used for callbacks.

| Feature | `struct` (Structure) | `union` |
|---|---|---|
| **Memory layout** | Each member gets its own distinct memory space | All members **share the same memory offset** |
| **Total size** | Sum of member sizes + alignment padding | Size of the **largest member** + alignment padding |
| **Concurrent access** | All members hold valid values simultaneously | Only the **most recently written** member is valid |
| **Use case** | Heterogeneous records (employee, packet header) | Memory-constrained hardware registers / variant types |

#### Dynamic Memory Allocation (`<stdlib.h>`)

| Function | Signature / Syntax | Initialization | Failure Return | Notes |
|---|---|---|---|---|
| `malloc` | `malloc(n * sizeof(int))` | Uninitialized (garbage) | `NULL` | Single argument (total bytes) |
| `calloc` | `calloc(n, sizeof(int))` | **Zero-initialized** (`0`) | `NULL` | Two arguments (count, element size) |
| `realloc` | `realloc(ptr, new_bytes)` | Existing data preserved; new bytes uninitialized | `NULL` (original block untouched) | Resizes heap block; assign to temp pointer first |
| `free` | `free(ptr)` | Releases heap block | Returns `void` | Always set `ptr = NULL` afterward to avoid dangling pointer |

#### File I/O and Preprocessor Macros

- **File Modes**: `"r"` (read, must exist), `"w"` (write, truncates or creates), `"a"` (append, creates if missing), `"r+"` / `"w+"` / `"a+"` (read + write), plus `"b"` for binary (`"rb"`, `"wb"`).
- **Random Access & Status**: `fseek(fp, offset, origin)` repositions the file pointer (`SEEK_SET`, `SEEK_CUR`, `SEEK_END`); `ftell(fp)` returns current byte offset; `rewind(fp)` resets to start; `feof(fp)` checks whether the end-of-file indicator has been set after a read attempt.
- **Preprocessor (`#define`)**: Performs literal **textual substitution** before compilation. Macros support multi-line definitions via trailing backslash `\` and function-like macros (`#define SQ(x) ((x)*(x))`), **but provide zero automatic type checking** and can double-evaluate arguments with side effects like `SQ(i++)`.

```mermaid
flowchart TD
  C["C Source Code"] --> P["Preprocessor (#include, #define)"]
  P --> COMP["Compiler (Type Check and Assembly)"]
  COMP --> OBJ["Object File (.o / .obj)"]
  OBJ --> LINK["Linker (Static / Dynamic Libs)"]
  LINK --> MEM["Process Memory Layout"]
  MEM --> TXT["Text Segment (Code, Read-Only)"]
  MEM --> DAT["Data and BSS (Global, static)"]
  MEM --> HP["Heap (malloc, calloc, realloc)"]
  MEM --> STK["Stack (auto vars, Recursion frames)"]
```

The diagram traces a C program from preprocessing through runtime memory placement. Preprocessing expands `#define` macros purely as text without type validation, after which compilation and linking bind segments into distinct runtime regions: immutable code in Text, `static` and global data in Data/BSS, dynamic heap allocations managed manually via `malloc`/`free`, and automatic local variables and call frames pushed onto the Stack.

### 3. Object-Oriented Programming (OOP) Pillars and Relationships

In OOP, a **class** is a user-defined blueprint specifying data attributes (state) and methods (behavior), while an **object** is a concrete runtime instance occupying memory.

1. **Encapsulation**: Bundling data and operating methods into one unit (class) and restricting direct access via visibility modifiers (`private`, `protected`, `public`).
2. **Abstraction**: Hiding internal implementation complexity and exposing only essential interfaces (implemented via `abstract` classes and `interface` contracts).
3. **Inheritance (`is-a`)**: Enabling a derived class to reuse and extend a base class. A subclass inherits `public` and `protected` members (and package-private in Java), **never `private` members**, constructors, or C++ `friend` functions.
   - **Types**: Single, Multilevel, Hierarchical, Multiple (supported in C++ directly; in Java only via `interface`s), and Hybrid.
   - **Diamond Problem**: Occurs in multiple inheritance when `D` inherits from `B` and `C`, both inheriting from `A`, causing ambiguity over `A`'s copy. Solved in C++ by declaring `B` and `C` as **`virtual public A`**.
4. **Polymorphism ("many forms")**:
   - **Compile-time (Static / Early Binding)**: Method Overloading (same name, different parameter count/type — return type alone cannot overload) and C++ Operator Overloading. Faster than dynamic binding because target address is resolved at compile time.
   - **Runtime (Dynamic / Late Binding)**: Method Overriding where a base pointer/reference invokes a subclass implementation via **dynamic dispatch** (`virtual` functions and vtable/vptr in C++; non-`static`, non-`final`, non-`private` methods in Java).

- **Association vs Aggregation vs Composition**:
  - **Association**: General link between independent objects (e.g., Teacher–Student).
  - **Aggregation (Weak `has-a`)**: Whole contains parts, but parts survive if the whole is destroyed (e.g., Department–Professor).
  - **Composition (Strong `part-of`)**: Child object's lifecycle strictly depends on the parent; destroying the parent destroys the child (e.g., House–Room).

### 4. C++, Java, and Python Exam Idioms

| Feature | C++ | Java | Python |
|---|---|---|---|
| **Execution model** | Ahead-of-time native machine code | Bytecode (`.class`) executed on **JVM** | Interpreted bytecode (CPython `.pyc`) |
| **Current object keyword** | `this` (pointer `this->x`) | `this` (reference `this.x`) | `self` (explicit first parameter) |
| **Polymorphism default** | Non-virtual by default (`virtual` opts in) | Virtual by default (except `final`/`static`/`private`) | Duck typing (all methods dynamically bound) |
| **Memory & cleanup** | Manual (`new`/`delete`) + **Destructors** (`virtual ~Base()`) | Automatic **Garbage Collection** (no destructors) | Reference counting + cyclic GC |
| **Multiple inheritance** | Multiple class inheritance + `virtual` base | Single class `extends`; multiple `implements` interfaces | Multiple class inheritance (C3 MRO) |

#### Key C++, Java, and Python Traps Tested by IBPS

- **C++ Specifics**:
  - **Namespaces**: Group identifiers to avoid collisions; `using namespace std;` avoids qualifying names, and **two different namespaces CAN declare identically named identifiers**.
  - **Manipulators (`<iomanip>` / `<iostream>`)**: `endl` inserts a newline and flushes the stream buffer; `setw(n)` sets the output field width for the next item.
  - **Primitive Types**: `int`, `float`, `double`, `char`, `bool`, `wchar_t` are valid; **`real` is NOT a valid C++ data type**.
- **Java Architecture & Keywords**:
  - **JDK vs JRE vs JVM**: `JVM` executes bytecode (`Stack`, `Heap`, `PC Register`, and **`Metaspace`**—which replaced `PermGen` in **Java 8+** to store class metadata in native memory); `JRE = JVM + core class libraries`; `JDK = JRE + compiler (javac) + tools`.
  - **Constructors**: If no constructor is declared, the compiler injects a **default no-arg constructor**. If a subclass constructor omits an explicit `super(...)` or `this(...)`, the compiler inserts **`super()`** (parent no-arg constructor) as its first line.
  - **`static`**: Belongs to the class rather than any instance; accessible without instantiating an object.
  - **`final`**: Constant variable (cannot reassign), method cannot be overridden, class cannot be subclassed (e.g., `String`).
  - **Exceptions**: `try-catch-finally` (`finally` always runs unless `System.exit()`). **Checked exceptions** (checked at compile time, e.g., `IOException`, **`ClassNotFoundException`** when `Class.forName()` fails at runtime) vs **Unchecked / Runtime exceptions** (`NullPointerException`, `ArithmeticException`, `ArrayIndexOutOfBoundsException`) vs **Errors** (`OutOfMemoryError`, `NoClassDefFoundError` when a class present at compile time vanishes at runtime).
- **Python Specifics**:
  - **Identifiers**: Must start with a letter or `_`, contain only `A–Z`, `a–z`, `0–9`, `_`, and cannot be a keyword (`for`, `class`, `def`).
  - **Slicing & Indexing**: `a = (1, 2, 3, 4, 5)` → `a[-4:-1]` evaluates to `(2, 3, 4)` (start inclusive, stop exclusive); `list.insert(1, "John")` inserts at index `1` shifting existing elements right.
  - **File Modes, Dicts, CLI & Regex**: `'a'` appends without erasing existing content; `key in dict` checks dictionary key membership in $O(1)$ average time; `sys.argv` holds CLI arguments (`sys.argv[0]` is script name); `re.findall(r'[A-Z]+', "IBPS_SO_IT_2024")` returns `['IBPS', 'SO', 'IT']`.

## Mnemonics

- **`A-R-S-E` Storage Classes**: **A**uto (`stack`, garbage), **R**egister (`CPU`, garbage), **S**tatic (`0`, persists), **E**xtern (`0`, global across files).
- **`E-A-I-P` Four Pillars**: **E**ncapsulation (hide data inside box), **A**bstraction (show only dashboard), **I**nheritance (reuse parent DNA), **P**olymorphism (one interface, many forms).
- **Composition vs Aggregation**: **C**omposition = **C**oupled lifecycle (parent dies → child dies); **A**ggregation = **A**part lifecycle (child lives independently).
- **Java Exception Pair**: `ClassNotFoundException` = Checked exception during dynamic string loading (`Class.forName`); `NoClassDefFoundError` = Linkage `Error` when compiled `.class` disappears at runtime.

## Related notes

- [[Data Structures and Algorithms]]
- [[Computer Organization and Compiler Design]]
- [[Web Technologies and Server Stack]]
- [[Software Engineering and Testing]]
- [[Number Systems Logic and Abbreviations]]
- [[01_Study_Plan|3-Day Study Plan]]

## Likely questions and PYQs

- **PYQ (`2025`, IBPS SO IT Mains, Q18 / Adda247 & ixamBee 2025 PDFs)**: What is the output of `int x = 10; printf("%d %d", x++, ++x);`? — Answer: **Undefined behavior** (modifying `x` twice without an intervening sequence point). Source: [IBPS SO IT PYQs](https://www.bankersadda.com/ibps-so-previous-year-question-paper/).
- **PYQ (`2025`, IBPS SO IT Mains, Q19 & Q22 & Q25 / Adda247 2025 PDF)**: Which C function repositions the file pointer (`fseek()`), which Java checked exception is thrown when dynamic loading cannot locate a class (`ClassNotFoundException`), and where does Java 8+ store class metadata at runtime (`Metaspace`)? Source: [IBPS SO IT PYQs](https://www.bankersadda.com/ibps-so-previous-year-question-paper/).
- **PYQ (`2025`, IBPS SO IT Mains, Q23 & Q24 & Q48)**: Static binding is faster than dynamic binding and applies to method overloading; a subclass inherits all base members except `private` members; `Real` is not a valid C++ primitive type. Source: [ixamBee Scale-II Hub](https://www.ixambee.com/exams/ibps-rrb-officer-scale-ii-exam-syllabus).
- **PYQ (`2024`, IBPS SO IT Mains, Q2, Q5, Q14)**: Valid pointer arithmetic includes addition/subtraction with integers; `endl` inserts a newline while `setw` sets field width; in Composition, the child lifecycle depends on the parent object. Source: [IBPS SO IT PYQs](https://www.bankersadda.com/ibps-so-previous-year-question-paper/).
- **Expected (`P1-1.6`, source: https://www.oliveboard.in/blog/ibps-rrb-it-officer-quiz/)**: Differentiate `calloc(n, size)` from `malloc(size)` when allocating an integer array in C, and identify how C++ resolves the Diamond Problem in hybrid inheritance (`virtual` base class).

> [!summary] Quick revision
> - C has **no native `string` type** (`char[]` ending in `'\0'`); `sqrt()` belongs to `<math.h>`, `malloc/calloc/realloc/free` to `<stdlib.h>`, and `fseek/ftell/rewind/feof` to `<stdio.h>`.
> - `static` and `extern` variables default to **`0`**, whereas `auto` and `register` start with **garbage values**.
> - `struct` allocates separate memory for every member; `union` shares one block sized to its **largest member**.
> - `#define` macros expand before compilation with **no type checking**; `printf("%d %d", x++, ++x)` is **Undefined Behavior**.
> - Valid pointer arithmetic allows `ptr ± int` and `ptr1 - ptr2`; pointer addition, multiplication, and division are invalid.
> - Subclasses inherit `public` and `protected` members, never `private` members; C++ solves Diamond ambiguity via **`virtual` base classes**.
> - **Compile-time binding** = Method/Operator Overloading; **Runtime (dynamic) binding** = Method Overriding via virtual dispatch.
> - In **Java 8+**, **`Metaspace`** replaced `PermGen`; the compiler supplies a default no-arg constructor and implicit `super()` if none are written.
