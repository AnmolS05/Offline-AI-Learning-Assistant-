# PART 2 — Computer Science Fundamentals

> **How does a piece of silicon and plastic actually think, remember, and run our Offline AI Tutor?**

---

## Chapter 2.1 — Hardware vs Software & Bits/Bytes

- **Level 1 (15-year-old)**: **Hardware** is the physical stuff you can touch (the laptop, screen, keyboard, battery). **Software** is the invisible instructions telling the hardware what to do (Windows, Chrome, Python, Offline AI Tutor).
- **Bits & Bytes**: Inside every computer are billions of tiny switches that are either **OFF (`0`)** or **ON (`1`)**. One switch is a **bit**. Eight bits together make a **byte** (enough to store one letter like `A`).
  - `1 KB` = 1,024 bytes (a short note)
  - `1 MB` = 1,024 KB (our quantized `science_tiny_q80.bin` is `1.007 MB`)
  - `1 GB` = 1,024 MB (our laptop has `15.73 GB` of RAM)

### Why This Matters in Our Project
When we shrink our `stories42M` model from `159.28 MB` (FP32, 4 bytes per number) to `42.27 MB` (INT8, 1 byte per number), we literally use **4× fewer bytes** to store every number in the AI's brain!

---

## Chapter 2.2 — CPU, GPU, RAM, and Storage

| Component | Everyday Analogy | Role in Offline AI Tutor |
|-----------|------------------|------------------------|
| **CPU** | The chef cooking one step at a time | Runs Python (`src/server.py`) and C (`llama2.c/runq.exe`) — **no GPU needed** |
| **GPU** | 1,000 mini-chefs chopping carrots at once | Great for training giant AI, *not* present on rural classroom laptops |
| **RAM** | The kitchen countertop (fast, clears when turned off) | Holds active server state, SQLite buffers, and mapped model weights |
| **Storage (SSD/HDD)** | The pantry (slower, keeps food when power is off) | Stores `data/models/*.bin`, `data/tutor.db`, and all `.py`/`.html` files |

### Cores & Threads
Our benchmark laptop (Intel i5-11400H) has **6 physical cores** (6 real kitchens) and **12 logical threads** (Hyper-Threading — pretending each kitchen has 2 chefs sharing 1 stove). That is why using all 12 threads *slowed down* `runq.exe` from `359.77 tok/s` (2T) to `195.08 tok/s` (12T)!

---

## Chapter 2.3 — Stack vs Heap Memory & `mmap`

- **Stack**: Like a neat stack of cafeteria plates — fast, tiny, automatic cleanup when a function finishes.
- **Heap**: Like a big warehouse — you request space (`malloc` in C) and must remember to return it (`free`).
- **`mmap` (Memory-Mapped File)**: Used by `llama2.c` (`win.c` wraps Windows `CreateFileMapping`/`MapViewOfFile`). Instead of copying a 159 MB model into RAM before starting, the Operating System maps the file directly so pieces are loaded **only when needed**.

---

## Chapter 2.4 — Terminals, Compilers vs Interpreters & Git

- **Terminal (PowerShell / Command Prompt)**: A text box where you type direct commands to the computer:
  ```powershell
  python tests/test_all.py -v
  ```
- **Interpreter (Python)**: Reads and runs your `.py` file line by line. Easy to write, slower for heavy math.
- **Compiler (GCC / MinGW-W64)**: Translates C code (`runq.c`) into a fast standalone machine-code program (`runq.exe`). Hard to write, blazing fast to run.
- **Virtual Environments & Libraries**: A library is reusable code someone else wrote (like `sentencepiece` or `torch`). Python's built-in **standard library** (`http.server`, `sqlite3`, `queue`, `threading`) needs **zero installation**.
- **Git**: A time machine for code. Our repository has 11 commits tracking every milestone from `b5d262e` (init) to `4da00ae` (Milestone v1.0).

---

## Chapter 2.5 — Active Recall
See `textbook/exercises/part_02_to_05_exercises.md` for practice questions and solutions.
