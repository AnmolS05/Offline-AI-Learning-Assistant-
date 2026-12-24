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
