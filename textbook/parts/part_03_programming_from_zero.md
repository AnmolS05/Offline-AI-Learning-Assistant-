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
