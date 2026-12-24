# OFFLINE AI TUTOR — THE ULTIMATE ZERO-TO-ENGINEER TEXTBOOK

**A Visual, Beginner-to-Engineer Course Based on the Offline Class 6–8 English Science AI Tutor Repository**

- **Target Audience**: Absolute beginners (10th-standard / zero prior coding or AI knowledge) → Engineering Interview Mastery
- **Offline-Ready**: All referenced diagrams and content are stored locally in this repository.
- **Honesty Guarantee**: Every code reference, architecture claim, and benchmark number is verified directly against the repository source files and recorded JSON outputs.

---

## Table of Contents

1. [PART 1 — The Big Picture](#part-1--the-big-picture)
2. [PART 2 — Computer Science Fundamentals](#part-2--computer-science-fundamentals)
3. [PART 3 — Programming From Absolute Zero](#part-3--programming-from-absolute-zero)
4. [PART 4 — Mathematics Behind the Project](#part-4--mathematics-behind-the-project)
5. [PART 5 — Artificial Intelligence From Zero](#part-5--artificial-intelligence-from-zero)
6. [PART 6 — Building the Science Knowledge Base](#part-6--building-the-science-knowledge-base)
7. [PART 7 — Tokenization and SentencePiece](#part-7--tokenization-and-sentencepiece)
8. [PART 8 — Training the Tiny Science Language Model](#part-8--training-the-tiny-science-language-model)
9. [PART 9 — Native AI Inference Using llama2.c](#part-9--native-ai-inference-using-llama2c)
10. [PART 10 — CPU Optimization and Quantization](#part-10--cpu-optimization-and-quantization)
11. [PART 11 — Information Retrieval and Grounded Answers](#part-11--information-retrieval-and-grounded-answers)
12. [PART 12 — Backend Development (src/server.py & src/inference_engine.py)](#part-12--backend-development-srcserverpy--srcinference_enginepy)
13. [PART 13 — Networking and Classroom Concurrency](#part-13--networking-and-classroom-concurrency)
14. [PART 14 — SQLite and Answer Caching (src/database.py)](#part-14--sqlite-and-answer-caching-srcdatabasepy)
15. [PART 15 — Battery-Aware Computing (src/battery_manager.py)](#part-15--battery-aware-computing-srcbattery_managerpy)
16. [PART 16 — Frontend Development (static/index.html & static/teacher.html)](#part-16--frontend-development-staticindexhtml--staticteacherhtml)
17. [PART 17 — Complete System Integration](#part-17--complete-system-integration)
18. [PART 18 — Testing, Evaluation and Benchmarking](#part-18--testing-evaluation-and-benchmarking)
19. [PART 19 — Rebuilding the Entire Project From Scratch](#part-19--rebuilding-the-entire-project-from-scratch)
20. [PART 20 — Portfolio, Interview and Engineering Mastery](#part-20--portfolio-interview-and-engineering-mastery)

---

# PART 1 — The Big Picture

> **Before we write a single line of code, let's walk into a real classroom and see what we are building.**

---

## Chapter 1.1 — The Classroom Problem (Why Offline AI?)

### Scene 1: A Curious Observation
Imagine a 7th-standard classroom in a rural village. There are 30 students, one teacher, and a single laptop on the teacher's desk. There is **no Wi-Fi internet**, the electricity goes out for two hours every afternoon, and the laptop does not have an expensive gaming graphics card (**GPU**).

Now imagine a student raises her hand and asks: *"Ma'am, what is photosynthesis?"*

If the teacher tries to open ChatGPT, nothing happens. The spinning loading circle just sits there forever because ChatGPT lives on giant computers (**servers**) hundreds of kilometers away inside cloud data centers.

### Scene 2: The Big Idea
**Offline AI Tutor** flips that idea upside down.

Instead of sending every student's question over the internet to a distant company, we put a **tiny, fast, honest AI tutor directly inside that one classroom laptop**.

- **No internet required**: The laptop creates a local Wi-Fi hotspot inside the room.
- **No expensive GPU required**: It runs purely on the laptop's normal brain — the **CPU** (Central Processing Unit).
- **No fake science facts**: Before answering, it looks up the exact **Class 6–8 English Science** textbook paragraph and tells the student the **Grade, Chapter, and Page number**.
- **Built for power cuts**: It has a **Battery Mode** that slows down gently so the laptop lasts longer during an afternoon outage.

---

## Chapter 1.2 — What the Finished Application Does

![Offline AI Tutor Complete Classroom Architecture](../assets/diagrams/part01_system_architecture.svg)

There are two screens (web pages) built into this project — and neither one needs the internet:

1. **The Student Tutor Screen (`static/index.html`)**
   - A student types their Student ID (like `ananya-6a`).
   - They type a science question (like `"What is photosynthesis?"`).
   - They click **Ask Tutor**.
   - Words appear on the screen **one piece at a time** (this is called **streaming**), along with the exact textbook citation and how many milliseconds it took.

2. **The Teacher Dashboard (`static/teacher.html`)**
   - The teacher sees how many questions the class has asked.
   - They see the **Cache Hit Rate** — how many questions were repeated and answered instantly from memory.
   - They see which **students** are asking questions and which **chapters** are most active.
   - If an answer is ever wrong, the teacher clicks a red **Flag** button. That deletes the bad answer from the instant-answer memory so no other student sees it again.
   - They can switch the laptop between **Normal Mode** and **Battery Mode** with one click.

---

## Chapter 1.3 — Three-Layer Explanation: Offline AI vs ChatGPT

**Level 1 (Explain like I am 15):**
ChatGPT is like calling a genius professor on a mobile phone — you need signal, and the call costs money. Offline AI Tutor is like having a pocket science handbook and a fast little helper sitting right on the teacher's desk. No signal needed.

**Level 2 (Explain like I am a CS student):**
Standard AI chatbots send HTTP requests to cloud LLM APIs running on multi-GPU clusters. Offline AI Tutor runs a local Python standard-library HTTP server (`src/server.py`), pairs a TF-IDF textbook retriever (`src/retrieval.py`) with a quantized C transformer engine (`llama2.c/runq.exe`), and caches normalized answers in SQLite (`src/database.py`).

**Level 3 (Explain like I am in an engineering interview):**
This project optimizes for **edge constraints** — zero WAN connectivity, CPU-only inference, limited RAM, and battery budgets. By combining `mmap`-backed INT8 `Q8_0` inference, OpenMP thread tuning, FIFO request serialization over Server-Sent Events (SSE), and normalized SQLite caching, we achieve predictable latency on commodity hardware (verified host: Intel i5-11400H, 15.73 GB RAM) while mitigating small-model hallucinations via citation-backed TF-IDF retrieval.

---

## Chapter 1.4 — What Was Proposed vs What Was Actually Implemented

Honesty is a superpower in engineering. Our project was adapted from `ep-4.pdf` (*Projects That Get You Hired · #04*), which originally described a Kannada tutor. Here is the exact reality of what this repository contains:

| Feature | Original Idea (`ep-4.pdf`) | Actually Implemented in This Repo |
|---------|---------------------------|-----------------------------------|
| **Language** | Kannada | **English-medium Class 6–8 Science** |
| **Textbook Corpus** | Full state textbooks | 15 original Class 6–8 Science passages + 50 evaluation questions (`src/science_corpus.py`) |
| **AI Engine** | `llama2.c` | Upstream `karpathy/llama2.c` (MIT License), patched in `win.c`/`win.h` for MinGW-W64 GCC 15 |
| **Compression** | INT8 quantization | Real `Q8_0` quantization (`scripts/quantize_bin_to_q80.py`) |
| **Battery Mode** | Runtime savings on battery | `src/battery_manager.py` with **analytical estimates** (`140.0 min` vs `240.0 min`), not physical discharge tests |
| **Classroom Load** | 30 tablets | Simulated 1 / 10 / 30 **localhost** clients (`benchmarks/phase3_server_cache.json`), not 30 physical tablets |
| **Grounding** | Accurate textbook answers | TF-IDF retrieval (`93.27%` keyword recall vs `8.33%` tiny model alone on 50 questions) |

---

## Chapter 1.5 — Active Recall

Before moving to Part 2, test your understanding with the exercises in [part_01_exercises.md](../exercises/part_01_exercises.md). Try every question *before* peeking at [part_01_solutions.md](../solutions/part_01_solutions.md)!

---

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

---

# PART 3 — Programming From Absolute Zero

> **We only teach the exact Python, C, HTML, CSS, JavaScript, and SQL concepts used in Offline AI Tutor — zero fluff.**

---

## Chapter 3.1 — Python Essentials (Used in `src/` & `scripts/`)

### 1. Variables & Data Types
A variable is a labeled box holding a value:
```python
student_id = "ananya-6a"   # str (text)
max_tokens = 192           # int (whole number)
estimated_watts = 18.0     # float (decimal number)
cache_hit = True           # bool (True or False)
```
In `src/battery_manager.py`, these exact types live inside `@dataclass class PowerProfile`.

### 2. Lists, Dictionaries, and Sets
- **List (`[]`)**: Ordered tray of items. Example: `self.passages` in `src/retrieval.py`.
- **Dictionary (`{}`)**: Label → value lookup table (like a phonebook). Example: `COMMON_TYPOS = {"photosinthesis": "photosynthesis"}` in `src/database.py`.
- **Set (`{}`)**: Unique items only, super fast membership check. Example: `STOPWORDS` in `src/retrieval.py`.

### 3. Functions, Parameters & Return Values
```python
def format_citation(self, passage):
    return f"Class {passage['grade']} Science, Ch. '{passage['chapter']}', p. {passage['page']}"
```
- `def` creates a reusable recipe.
- `passage` is the **parameter** (ingredient).
- `return` hands back the finished result.

### 4. Loops, Conditions & Error Handling
- `if / else`: Makes a decision (e.g., `if self.current_mode == "battery": ...`).
- `for`: Repeats an action for every item in a list (e.g., looping over every textbook passage in `TextbookRetriever.__init__`).
- `try / except`: Catches errors safely instead of crashing the server (e.g., catching `BrokenPipeError` in `src/server.py` when a student closes their browser tab mid-answer!).

### 5. Modules & Imports
```python
from src.retrieval import TextbookRetriever
```
Instead of writing one giant 2,000-line file, we split code into small files (**modules**) and **import** what we need.

---

## Chapter 3.2 — C Essentials (Used in `llama2.c/run.c`, `runq.c`, `win.c`)

Why C? Because Python is too slow for millions of tiny decimal multiplications per second.
- **Pointers (`*`)**: A variable that stores the *memory address* of another variable instead of copying huge arrays.
- **`struct`**: Groups related variables together (just like Python's `@dataclass`).
- **Manual file reading (`fread`)**: C reads raw bytes from `.bin` files. **Real bug we hit in this project**: exporting empty `""` tokens for `<s>`/`</s>` caused `runq.c` (`fread(t->vocab[i], len, 1, file) != 1`) to fail on MinGW because reading `0` bytes returns `0`. Keeping `"<s>"` and `"</s>"` fixed it!

---

## Chapter 3.3 — HTML, CSS, JavaScript & SQL Overview

- **HTML** (`static/index.html`): The skeleton (headings, input boxes, buttons).
- **CSS** (`<style>`): The paint and layout (colors, rounded corners, spacing).
- **JavaScript** (`<script>`): The interactivity (`askTutor()` listens for button clicks and updates the page live using `EventSource`).
- **SQL** (`src/database.py`): The language for asking questions to our `data/tutor.db` database (`SELECT`, `INSERT`, `UPDATE`).

Each of these is explored deeply in **Part 14 (SQLite)** and **Part 16 (Frontend)**.

---

# PART 4 — Mathematics Behind the Project

> **No intimidating symbols without plain English and a solved number example.**

---

## Chapter 4.1 — Vectors, Dot Product & Cosine Similarity (Used in `src/retrieval.py`)

A **vector** is just a list of numbers representing a sentence's word scores.
Suppose our tiny vocabulary is `[photosynthesis, plants, heat]`:
- Question vector $\mathbf{a} = [1, 1, 0]$
- Passage vector $\mathbf{b} = [2, 1, 0]$

### 1. Dot Product
Multiply matching numbers and add them up:
$$\mathbf{a} \cdot \mathbf{b} = (1 \times 2) + (1 \times 1) + (0 \times 0) = 3$$

### 2. Vector Magnitude (Length)
$$\|\mathbf{a}\| = \sqrt{1^2 + 1^2 + 0^2} = \sqrt{2} \approx 1.414$$
$$\|\mathbf{b}\| = \sqrt{2^2 + 1^2 + 0^2} = \sqrt{5} \approx 2.236$$

### 3. Cosine Similarity
$$\text{cosine}(\mathbf{a}, \mathbf{b}) = \frac{\mathbf{a} \cdot \mathbf{b}}{\|\mathbf{a}\| \times \|\mathbf{b}\|} = \frac{3}{1.414 \times 2.236} = \frac{3}{3.162} \approx 0.949$$
- `1.0` means **exact same direction** (perfect match!).
- `0.0` means **nothing in common**.
In `src/retrieval.py`, `TextbookRetriever._cosine()` computes this exact formula!

---

## Chapter 4.2 — Quantization Math (Used in `scripts/quantize_bin_to_q80.py`)

How do we shrink a 32-bit decimal number (**FP32**) into an 8-bit whole number (**INT8**, range `-127` to `+127`)?

For a group of weights $w$:
1. Find the biggest absolute value: $w_{\max} = \max(|w|)$.
2. Compute the **scale**: $s = \frac{w_{\max}}{127}$.
3. Convert each weight to an integer: $q = \text{round}\!\left(\frac{w}{s}\right)$.
4. To use it later (dequantize): $\hat{w} = q \times s$.

### Worked Example
Suppose a group has $w_{\max} = 2.54$:
- $s = 2.54 / 127 = 0.02$
- A weight $w = 1.27$ becomes $q = \text{round}(1.27 / 0.02) = \text{round}(63.5) = 64$.
- Reconstructed: $\hat{w} = 64 \times 0.02 = 1.28$.
- **Quantization error**: $|1.28 - 1.27| = 0.01$!

That tiny rounding difference is why `stories42M_q80.bin` shrinks from **`159.28 MB` → `42.27 MB`** (`3.77×` smaller) with almost no quality loss.

---

## Chapter 4.3 — Battery Runtime & Speedup Formulas

- **Speedup**:
  $$\text{Speedup} = \frac{\text{New tok/s}}{\text{Baseline tok/s}} = \frac{220.10}{75.01} = 2.93\times$$
- **Battery Runtime (analytical estimate in `src/battery_manager.py`)**:
  $$\text{Minutes} = \frac{\text{Battery Wh}}{\text{Power (W)}} \times 60$$
  - Normal (`18.0 W`): $(42 / 18.0) \times 60 = \mathbf{140.0\text{ min}}$ (`3.11` 45-min classes)
  - Battery (`10.5 W`): $(42 / 10.5) \times 60 = \mathbf{240.0\text{ min}}$ (`5.33` 45-min classes)

---

# PART 5 — Artificial Intelligence From Zero

> **What is inside a Language Model? No magic — just numbers, patterns, and attention.**

---

## Chapter 5.1 — AI vs ML vs Deep Learning

- **AI (Artificial Intelligence)**: Any computer program that mimics human thinking (even simple `if/else` rules).
- **ML (Machine Learning)**: Programs that *learn patterns from data* instead of being hand-coded.
- **Deep Learning**: ML using giant stacks of simple math units (**neural networks**).

**Training vs Inference**:
- **Training** = studying for the exam (adjusting weights using `scripts/train_science_model.py`).
- **Inference** = taking the exam (using fixed weights to answer questions via `llama2.c/runq.exe`).

---

## Chapter 5.2 — Tokens, Embeddings & Transformers

1. **Tokens**: Text is chopped into pieces (words or subwords). Each piece gets an ID number.
2. **Embeddings**: Each ID looks up a row of numbers (a vector) describing its meaning.
3. **Transformer** (`llama2.c/model.py`):
   - **Self-Attention (Q, K, V)**: Every token asks a **Query (Q)**, compares it against every earlier token's **Key (K)**, and collects weighted **Values (V)**. That lets the model connect `"it"` back to `"photosynthesis"`.
   - **RMSNorm**: Keeps numbers from exploding or vanishing.
   - **RoPE (Rotary Positional Embedding)**: Tells the model *where* each word sits in the sentence.
   - **Feed-Forward Network (FFN)**: Processes the gathered context to predict the next token.
4. **Softmax & Autoregressive Generation**: Converts raw scores into probabilities, picks the next token, appends it to the sentence, and repeats!

---

## Chapter 5.3 — Why Small Models Hallucinate (And How We Fix It)

A **hallucination** is when an AI confidently invents a wrong fact. Our tiny 935K-parameter model only knows 5,169 training tokens — so **by itself**, it scored just **`8.33%`** keyword recall on our 50 science questions.

When we pair it with **TF-IDF textbook retrieval** (`src/retrieval.py`), it cites the exact Grade, Chapter, and Page and jumps to **`93.27%`** keyword recall (`86.0%` exact chapter top-1 match)!

---

# PART 6 — Building the Science Knowledge Base

## Chapter 6.1 — Inside `src/science_corpus.py`

Our project adapts `ep-4.pdf` from Kannada to **English-medium Class 6–8 Science**.
`src/science_corpus.py` holds two Python lists:
1. **`CORPUS`**: **15** original science passages (`15,531` chars total in `data/science_corpus.txt`), each with metadata:
   - `grade` (6, 7, or 8)
   - `chapter` (e.g., *Nutrition in Plants*)
   - `topic`
   - `page` (textbook page number for exact citations)
   - `text` (the actual science content)
2. **`EVAL_QUESTIONS`**: **50** test questions (`data/eval_50_questions.json`) used to score both retrieval and the tiny language model fairly.

`save_datasets(root)` exports both lists to `data/science_corpus.json`, `data/science_corpus.txt`, and `data/eval_50_questions.json`.

### Honest Dataset Limitations
- 15 short passages (~15.5 KB) is great for an educational prototype, but far smaller than a full state textbook.
- Both our tokenizer evaluation and our retrieval evaluation share this same 50-question set, so numbers reflect **dataset-specific performance**, not general science mastery across all possible questions.

---

# PART 7 — Tokenization and SentencePiece

## Chapter 7.1 — How BPE Works (Step by Step)
Computers only understand numbers, not letters. **Byte Pair Encoding (BPE)** repeatedly merges the most common neighboring pair of characters into a new token ID:
1. Start with individual characters: `p h o t o s y n t h e s i s`
2. Most common pair merges first: `p h` → `ph`, `t h` → `th`, `t i` → `ti`
3. Repeat until you reach your target **vocabulary size** (`vocab_size`).

## Chapter 7.2 — Real Benchmark: `src/tokenizer_eval.py`
We compared the **real default Llama 2 tokenizer** (`llama2.c/tokenizer.model`, `32,000` vocab) against two custom SentencePiece BPE models trained on `data/science_corpus.txt` (`benchmarks/tokenizer_comparison.json`):

| Tokenizer | Vocab Size | Avg Tokens / Question | Avg Tokens / Sentence | Note |
|-----------|------------|-----------------------|-----------------------|------|
| Llama 2 default | `32,000` | **`8.88`** | **`27.88`** | Baseline |
| Custom Science BPE | `512` | `12.54` (`-41.22%`) | `45.59` (`-63.52%`) | Too small — splits rare words |
| Custom Science BPE | **`1,024`** | **`9.10`** (`-2.48%`) | `34.03` (`-22.06%`) | **31.25× smaller vocab table!** |

*(Earlier in Phase 1/2 notes, `vocab_size=256` yielded `19.22` tokens/question — proving that a smaller vocabulary is **not** automatically better; vocab size and corpus size must scale together!)*

## Chapter 7.3 — Exporting to `data/science_tokenizer.bin`
`scripts/train_science_model.py` calls `export_tokenizer_bin()` to convert `science_spm.model` into the binary format `llama2.c/runq.c` expects (`max_token_length`, then `[score: float32, len: uint32, bytes]`).
**Real debugging catch**: Keeping `"<s>"` and `"</s>"` non-empty prevented `fread(ptr, 0, 1, file)` from failing with `failed read` on MinGW.

---

# PART 8 — Training the Tiny Science Language Model

## Chapter 8.1 — Walking Through `scripts/train_science_model.py`
Instead of writing a Transformer from scratch, this script cleanly reuses `llama2.c/model.py` (`ModelArgs`, `Transformer`) and `llama2.c/export.py` (`legacy_export`, `version2_export`).

### Exact Architecture (`benchmarks/science_model_training.json`)
- `vocab_size`: `1024` (matches `data/science_spm.model`)
- `dim`: `128`
- `n_layers`: `4`
- `n_heads`: `4` (`n_kv_heads=4`)
- `max_seq_len`: `96`
- **Total parameters**: **`935,040`** (~0.94M params)

### Training Loop (Lines 93–108)
1. Randomly pick `batch_size=8` chunks of `96` tokens (`x`) and the shifted next-token targets (`y`).
2. **Forward pass**: `model(x, y)` predicts next tokens and computes cross-entropy loss (`model.last_loss`).
3. **Backward pass**: `loss.backward()` computes gradients for every parameter.
4. **Clip & update**: `clip_grad_norm_(..., 1.0)` prevents exploding gradients; `AdamW(lr=3e-3)` updates weights.

### Real Measured Results
- **Training data**: `5,169` tokens
- **Steps**: `120` in **`10.28 s`** on CPU
- **Loss**: **`6.9465 → 3.4381`**
- **Exported checkpoints**:
  - `data/models/science_tiny_fp32.bin`: **`3.579 MB`**
  - `data/models/science_tiny_q80.bin`: **`1.007 MB`** (**`3.55×` smaller**)
- **Native `runq.exe` speed**: **`466.67 tok/s`**

---

# PART 9 — Native AI Inference Using `llama2.c`

## Chapter 9.1 — Upstream vs Project-Specific Code
- **Upstream (`karpathy/llama2.c`, MIT License)**: `run.c` (FP32), `runq.c` (INT8 Q8_0), `model.py`, `export.py`.
- **Project-specific patches**: `llama2.c/win.c` and `llama2.c/win.h` patched for **MinGW-W64 GCC 15/16** compatibility (`DWORD` cast and `clock_gettime` guard).
- **Project-owned Python wrapper**: `src/inference_engine.py` spawns `runq.exe` / `runomp.exe` / `run.exe` as a subprocess, passes `OMP_NUM_THREADS`, streams `stdout` in 16-char chunks, and safely terminates the process in a `finally:` block if the student disconnects.

## Chapter 9.2 — How `run.c` / `runq.c` Executes
1. **Open & `mmap`** the `.bin` checkpoint file (zero-copy loading via Windows `CreateFileMapping`/`MapViewOfFile` in `win.c`).
2. **Read header** (model dimensions, `vocab_size`, `group_size`, `shared_classifier`).
3. **Load tokenizer** (`tokenizer.bin` or `science_tokenizer.bin`).
4. **Autoregressive loop**: For each step, run `forward()` (RMSNorm → QKV Attention with RoPE → FFN → Softmax) to pick the next token and print it to `stdout`.

## Chapter 9.3 — Windows Build Commands
Compiled with WinLibs MinGW-W64 GCC 16.2.0 (`benchmarks/toolchain_check.c` verifies OpenMP `max_threads=12`), producing:
- `llama2.c/run.exe` (FP32, 1 thread)
- `llama2.c/runomp.exe` (FP32 + OpenMP + AVX2)
- `llama2.c/runq.exe` (INT8 `Q8_0` + OpenMP + AVX2)

---

# PART 10 — CPU Optimization and Quantization

## Chapter 10.1 — `scripts/quantize_bin_to_q80.py`
Converts a legacy **v0 FP32** `.bin` checkpoint to the **v2 INT8 `Q8_0`** format read by `runq.c` (`magic=0x616B3432`, `version=2`, `group_size=64`).
- `quantize_q80(arr, group_size=64)` reshapes weights into groups of 64, finds `scale = max(|w|) / 127.0`, and stores `int8` values + per-group `float32` scales.
- LayerNorm weights (`rms_att`, `rms_ffn`, `rms_final`) stay in **FP32** because they are tiny and sensitive to rounding.

## Chapter 10.2 — Real FP32 vs INT8 Benchmarks (Intel i5-11400H, 6C/12T)
From `README.md` and `benchmarks/llama2c_baseline.json` (128 steps, `-t 0.0`, `"Once upon a time"`):

| Model | Engine | Size | Best Threads | Peak `tok/s` | `12T` (HT) | Peak RAM | Speedup vs `run.exe` |
|-------|--------|------|--------------|--------------|------------|----------|----------------------|
| `stories15M` | `run.exe` (FP32) | 58.00 MB | 1T | 204.51 | — | 65.44 MB | 1.00× |
| `stories15M` | `runomp.exe` (FP32+OMP) | 58.00 MB | 2T | 291.28 | 196.29 | 65.66 MB | 1.42× |
| `stories15M` | `runq.exe` (INT8 Q8_0) | **16.31 MB** | 2T | **359.77** | 195.08 | **59.30 MB** | **1.76×** |
| `stories42M` | `run.exe` (FP32) | 159.28 MB | 1T | 75.01 | — | 169.17 MB | 1.00× |
| `stories42M` | `runomp.exe` (FP32+OMP) | 159.28 MB | 4T | 131.06 | 116.51 | 169.53 MB | 1.75× |
| `stories42M` | `runq.exe` (INT8 Q8_0) | **42.27 MB** | 4T | **220.10** | 157.57 | **115.01 MB** | **2.93×** |

### Why More Threads Can Be *Slower*
On small matrices, CPU inference is **memory-bandwidth bound**. Jumping to `12` Hyper-Threads adds OpenMP barrier overhead and cache contention, dropping `15M` INT8 from **`359.77` → `195.08 tok/s`**.

---

# PART 11 — Information Retrieval and Grounded Answers

## Chapter 11.1 — Inside `src/retrieval.py` (Pure-Python TF-IDF)
Instead of installing heavy ML search libraries, `src/retrieval.py` uses only Python's standard library (`math`, `re`, `collections.Counter`).
1. **`tokenize_text(text)`**: Lowercases, strips punctuation via regex `[a-z0-9]+`, and drops `STOPWORDS` (`"the"`, `"is"`, `"what"`, etc.) and 1-letter tokens.
2. **`IDF` (Inverse Document Frequency)**: Rare science words (like `"chlorophyll"`) get a *higher* weight than common words:
   $$\text{idf}(t) = \ln\!\left(\frac{1 + N}{1 + \text{df}(t)}\right) + 1.0$$
3. **`_vectorize(tokens)`**: Computes TF × IDF for each token.
4. **`retrieve(query, top_k=2)`**: Scores every passage using `_cosine(q_vec, d_vec)` and sorts descending.
5. **`format_citation(passage)`**: Formats `"Class {grade} Science, Ch. '{chapter}', p. {page}"`.

## Chapter 11.2 — Why Retrieval Beats a Tiny Model Alone
From `benchmarks/retrieval_vs_model.json` on the 50 Class 6–8 Science questions:
- **Tiny model alone (`runq.exe` + `science_tiny_q80.bin`)**: **`8.33%`** avg keyword recall.
- **Model + TF-IDF textbook retrieval**: **`86.0%`** exact chapter top-1 match, **`93.27%`** avg keyword recall!

**Important honesty note**: Keyword recall measures whether expected science terms appear in the answer — it is *not* equivalent to general open-ended comprehension accuracy.

---

# PART 12 — Backend Development (`src/server.py` & `src/inference_engine.py`)

## Chapter 12.1 — Every Implemented HTTP Endpoint
Built purely on Python's `http.server.ThreadingHTTPServer` (zero external web frameworks!):

| Method | Path | Purpose |
|--------|------|---------|
| `GET` | `/` or `/index.html` | Serves `static/index.html` (Student UI) |
| `GET` | `/teacher` or `/teacher.html` | Serves `static/teacher.html` (Teacher Dashboard) |
| `GET` | `/api/status` | Returns `engine_mode`, `queue_depth`, and `battery.status()` |
| `GET` | `/api/dashboard` | Returns aggregated SQLite stats for Teacher Dashboard |
| `GET` | `/api/ask?student=...&q=...` | Streams answer over **Server-Sent Events (SSE)** (`meta`, `token`, `done`, `error`) |
| `POST` | `/api/power` | Switches `normal` / `battery` mode |
| `POST` | `/api/flag` | Flags a `log_id` and invalidates its `answer_cache` entry |
| `POST` | `/api/quiz` | Logs a chapter quiz score into `quiz_results` |

## Chapter 12.2 — `src/inference_engine.py`
`InferenceEngine._select_backend()` checks for native C binaries in priority order (`runq.exe` → `runomp.exe` → `run.exe` → POSIX `runq`/`run`).
- If present: spawns the binary with `OMP_NUM_THREADS` and streams stdout chunks.
- If absent: cleanly returns **`retrieval-grounded-fallback`** using the textbook passage and citation (if `score < 0.08`, honestly tells the student it could not find a strong match).

---

# PART 13 — Networking and Classroom Concurrency

## Chapter 13.1 — How 30 Tablets Share One Laptop
- Tablets connect to the laptop's **local Wi-Fi hotspot** (LAN — no internet).
- `ThreadingHTTPServer` spawns a thread per incoming HTTP request.
- Inside `ClassroomServerState`:
  - **Cache hits** bypass the queue completely and return immediately from SQLite.
  - **Cache misses** enter a bounded FIFO `queue.Queue(maxsize=64)` and acquire `self._inference_lock` so the CPU never thrashes by running 30 models at once.
  - If a student closes their tab mid-stream, `_emit()` catches `(BrokenPipeError, ConnectionResetError, OSError)` and returns `False`, stopping generation immediately.

## Chapter 13.2 — Real Concurrency Benchmarks (`benchmarks/phase3_server_cache.json`)
*(Measured with **simulated localhost clients**, not 30 physical Wi-Fi tablets.)*

| Simulated Tablets | Uncached TTFT | Cached TTFT |
|-------------------|---------------|-------------|
| `1` | `229.90 ms` | **`5.12 ms`** (**44.9× faster**) |
| `10` | avg `76.99 ms` (max `145.83 ms`) | avg **`37.05 ms`** (max `45.57 ms`) |
| `30` | avg `253.46 ms` (max `645.11 ms`) | avg **`225.96 ms`** (max `555.22 ms`) |

- Simulated 30-student / 50-question repeat+typo session: **`35/50` hits = `70.0%` cache hit rate** (`15` unique entries).

---

# PART 14 — SQLite and Answer Caching (`src/database.py`)

## Chapter 14.1 — Question Normalization
Before looking up SQLite, `normalize_question(question)`:
1. Lowercases and strips punctuation (`re.findall(r"[a-z0-9]+", ...)`).
2. Fixes common typos via `COMMON_TYPOS` (e.g., `"photosinthesis"` → `"photosynthesis"`).
3. Drops `FILLER_WORDS` (`"what"`, `"is"`, `"the"`, `"please"`, `"explain"`).
4. Sorts unique remaining words (`" ".join(sorted(set(core)))`).

That way, `"What is photosynthesis?"`, `"Explain photosinthesis please"`, and `"photosynthesis"` all hit the **exact same cache key**!

## Chapter 14.2 — The Three SQLite Tables (`data/tutor.db`)
1. **`answer_cache`**: `norm_key` (PK), `sample_question`, `answer`, `citation`, `chapter`, `hit_count`, `flagged`, `created_at`.
2. **`student_logs`**: `id` (PK autoincrement), `student_id`, `question`, `norm_key`, `chapter`, `cache_hit`, `latency_ms`, `flagged`, `created_at`.
3. **`quiz_results`**: `id` (PK autoincrement), `student_id`, `chapter`, `score`, `total`, `created_at`.

### Thread Safety & Teacher Flagging
- `TutorDatabase` wraps SQLite calls in `with self._lock, self._conn:` so concurrent tablet threads never corrupt the DB.
- Calling `flag_answer(log_id)` sets `flagged = 1` on **both** `student_logs` and `answer_cache`, immediately hiding the bad answer from future students.

---

# PART 15 — Battery-Aware Computing (`src/battery_manager.py`)

## Chapter 15.1 — Normal vs Battery Profiles
`BatteryManager` controls two runtime levers: `OMP_NUM_THREADS` and `max_tokens`. It also optionally queries live OS battery status via `psutil.sensors_battery()` with graceful fallback to `"manual"` mode.

From `benchmarks/battery_mode.json` (`runq.exe` on `stories15M_q80.bin`, `42 Wh` laptop battery):

| Mode | Threads | Max Tokens | Est. Power | Native `tok/s` | Est. Runtime | 45-min Classes |
|------|---------|------------|------------|----------------|--------------|----------------|
| **Normal** | `6T` | `192` | `18.0 W` | **`313.88`** | `140.0 min` | `3.11` |
| **Battery** | `2T` | `96` | `10.5 W` | **`258.86`** | **`240.0 min`** | **`5.33`** |

**Honest distinction**: The `tok/s` numbers are native C hardware measurements; the **battery minutes (`140.0` / `240.0`) are analytical estimates** (`battery_wh / watts * 60`), not physical discharge tests.

---

# PART 16 — Frontend Development (`static/index.html` & `static/teacher.html`)

## Chapter 16.1 — Zero-Dependency Offline Design
Both HTML files use **zero external CDNs, fonts, or JavaScript frameworks**. Every CSS rule and `<script>` lives inside the single HTML file so tablets load instantaneously over local Wi-Fi.

## Chapter 16.2 — Student UI (`static/index.html`)
When the student clicks **Ask Tutor**, `askTutor()`:
1. Reads `#student` and `#question`, trims whitespace, and URL-encodes them.
2. Opens a live SSE connection: `new EventSource('/api/ask?student=...&q=...')`.
3. Listens for 4 named server events:
   - `meta`: displays `Cache Hit` or `Generated`, textbook citation, and `engine_mode`.
   - `token`: appends each streamed text chunk into `#answer`.
   - `done`: appends `latency_ms` and closes the `EventSource`.
   - `error`: displays `"Stream ended or server busy."` and closes cleanly.

## Chapter 16.3 — Teacher Dashboard (`static/teacher.html`)
- `load()` fetches `/api/dashboard` and `/api/status` in parallel with `Promise.all(...)` and refreshes every `5000 ms` (`setInterval(load, 5000)`).
- Renders 4 stat cards (Total Questions, Cache Hit Rate, Flagged Answers, Power Mode + live OS battery telemetry), plus 3 tables: **Per-Student Progress**, **Chapter Activity**, and **Recent Student Questions**.
- `flag(id)` sends `POST /api/flag` with `{log_id: id}` and reloads the dashboard.
- `setPower(mode)` sends `POST /api/power` with `{mode}` (`normal` or `battery`) and reloads.

---

# PART 17 — Complete System Integration

## End-to-End Trace: Two Students Asking the Same Question

### Scenario A — First Student (Cache Miss)
1. **Browser** (`static/index.html`): opens `EventSource('/api/ask?student=ananya-6a&q=What%20is%20photosynthesis%3F')`.
2. **Server** (`src/server.py`): calls `state.db.get_cached_answer(question)` → returns `None` (miss).
3. **Queue**: pushes `1` into `state.request_queue`, acquires `state._inference_lock`.
4. **Retriever + Engine** (`src/inference_engine.py` → `src/retrieval.py`): finds top passage (`Class 7 Science, Ch. 'Nutrition in Plants'`), spawns `runq.exe` with `OMP_NUM_THREADS` from `state.battery.get_profile()`.
5. **Streaming**: emits `meta`, then each `token` chunk as it arrives.
6. **Persist**: calls `state.db.store_answer(...)` and `state.db.log_student_question(..., cache_hit=False, latency_ms)`.
7. **Finish**: emits `done` and releases queue slot + lock.

### Scenario B — Second Student With a Typo (Cache Hit)
1. **Browser**: sends `"explain photosinthesis please"`.
2. **Normalization** (`src/database.py`): fixes typo → `"photosynthesis"`.
3. **SQLite**: hits `answer_cache`, increments `hit_count`, logs `cache_hit=True`.
4. **Bypass**: skips queue & `runq.exe` completely — streams answer back in ~`5.12 ms` (1-tablet benchmark)!

---

# PART 18 — Testing, Evaluation and Benchmarking

## Chapter 18.1 — Running the Tests
```powershell
python tests/test_all.py -v
python tests/test_phase3.py -v
python tests/test_phase4.py -v
```
- `tests/test_all.py`: Unit & integration tests for corpus, retrieval, database, battery manager, and server.
- `tests/test_phase3.py`: Battery sensing, disconnect handling, and cache validation.
- `tests/test_phase4.py`: End-to-end teacher dashboard and API verification.
(11/11 total tests passing at Milestone v1.0 completion, per `CHANGELOG.md`.)

## Chapter 18.2 — Reproducible Benchmarks & Honest Measurement Types
| Benchmark Script | Output JSON | Measurement Type |
|------------------|-------------|------------------|
| `benchmarks/bench_llama2c.py` | `llama2c_baseline.json` | Native C hardware (`tok/s`, RAM) |
| `benchmarks/bench_battery.py` | `battery_mode.json` | Native `tok/s` + **analytical** battery minutes |
| `benchmarks/bench_suite.py` | `results.json` | Tokenizer, retrieval & simulated concurrency |
| `benchmarks/eval_accuracy.py` | `retrieval_vs_model.json` | Real `runq.exe` + TF-IDF keyword recall |
| Phase 3 server test | `phase3_server_cache.json` | **Simulated localhost** tablets + real SQLite |
| `scripts/train_science_model.py` | `science_model_training.json` | Real PyTorch CPU training |
| `src/tokenizer_eval.py` | `tokenizer_comparison.json` | Real SentencePiece BPE |

---

# PART 19 — Rebuilding the Entire Project From Scratch

## Milestone Order (From an Empty Folder)
1. **Environment**: Install Python 3.12+ and MinGW-W64 GCC (`winget`) with OpenMP; verify with `benchmarks/toolchain_check.c`.
2. **Corpus**: Create `src/science_corpus.py` (`CORPUS`, `EVAL_QUESTIONS`, `save_datasets`).
3. **Retrieval**: Create `src/retrieval.py` (`tokenize_text`, `TextbookRetriever`).
4. **Tokenizer**: Create `src/tokenizer_eval.py` and train `512` & `1024` SentencePiece BPE models.
5. **Tiny Model**: Create `scripts/train_science_model.py` reusing `llama2.c/model.py` & `export.py`; export `science_tokenizer.bin`, `science_tiny_fp32.bin`, and `science_tiny_q80.bin`.
6. **Native Inference**: Clone `karpathy/llama2.c`, apply `win.c`/`win.h` MinGW GCC 15 patch, compile `run.exe`, `runomp.exe`, `runq.exe`.
7. **Quantization**: Create `scripts/quantize_bin_to_q80.py` to quantize `stories15M.bin` and `stories42M.bin` to `Q8_0`.
8. **Database & Cache**: Create `src/database.py` (`normalize_question`, `TutorDatabase`).
9. **Battery Manager**: Create `src/battery_manager.py` (`PowerProfile`, `BatteryManager`).
10. **Inference Wrapper**: Create `src/inference_engine.py` (`InferenceEngine`).
11. **HTTP + SSE Server**: Create `src/server.py` (`ClassroomServerState`, `make_handler`, `create_server`).
12. **Frontend UI**: Create `static/index.html` and `static/teacher.html`.
13. **Tests & Benchmarks**: Run `python tests/test_all.py -v` and `python benchmarks/bench_suite.py`.
14. **Launch**:
    ```powershell
    python -m src.server
    # Student UI: http://127.0.0.1:8080/
    # Teacher UI: http://127.0.0.1:8080/teacher
    ```

---

# PART 20 — Portfolio, Interview and Engineering Mastery

## 30-Second Pitch
> "I built an offline, CPU-only AI Science tutor for rural Class 6–8 classrooms extending Andrej Karpathy's `llama2.c`. It runs on one laptop over local Wi-Fi with zero internet, pairs INT8 `Q8_0` quantized inference with TF-IDF textbook retrieval for citation-backed answers (`93.27%` keyword recall vs `8.33%` tiny model alone), streams over SSE via a pure-stdlib Python server, caches normalized questions in SQLite (`70.0%` hit rate), and includes a teacher dashboard with answer flagging and battery-mode power control."

## Top Technical Interview Questions
1. **Why does INT8 `Q8_0` make CPU inference faster, not just smaller?**
   CPU inference is memory-bandwidth bound. Moving 4× less weight data reduces cache misses and DRAM traffic, delivering **`2.93×`** speedup on `stories42M` (`75.01` → `220.10 tok/s`).
2. **Why did 12 threads perform *worse* than 2–4 threads?**
   On small matrices, Hyper-Threading (`12T` on 6 physical cores) increases OpenMP barrier overhead and cache contention, dropping `15M` INT8 from **`359.77` → `195.08 tok/s`**.
3. **Why did you use TF-IDF retrieval alongside the model?**
   Our 935K-param model alone only scored `8.33%` keyword recall. Grounding with TF-IDF and Grade/Chapter/Page citations jumped recall to `93.27%` (`86.0%` exact chapter top-1).
4. **How do you handle 30 tablets hitting one laptop simultaneously?**
   Cache hits return immediately from SQLite; cache misses serialize through a bounded FIFO queue (`maxsize=64`) with SSE streaming and clean disconnect handling (`BrokenPipeError`/`ConnectionResetError`).
5. **Be honest about your authorship and limitations.**
   Clearly credit `karpathy/llama2.c` (MIT License) for the upstream C engine, explain your project-specific `win.c`/`win.h` patches, state that battery minutes are analytical estimates, and state that 30-tablet tests used simulated localhost clients.

## Final Mastery Assessment
To prove true engineering mastery, try completing these 4 tasks without looking at notes:
1. Draw the full request path from `static/index.html` to `data/tutor.db` and `runq.exe`.
2. Add a new typo rule to `COMMON_TYPOS` in `src/database.py` and verify it hits the cache.
3. Explain why `science_tokenizer.bin` failed when `<s>`/`</s>` were empty strings.
4. Re-run `python tests/test_all.py -v` and interpret the output.
