# ARCHITECTURE.md — Offline AI Tutor (v1.0)

```
Class 6-8 Science Corpus (15,531 chars)
   │
   ├──► Custom SentencePiece BPE (1024 vocab) ──► Tiny Llama-2 Science Model (935K, INT8 Q8_0)
   │
   └──► TF-IDF Retriever (src/retrieval.py) ──► Exact Class/Chapter/Page Citation
                                                       │
30 Tablets (Local Wi-Fi) ◄── SSE + FIFO Queue ◄── Offline HTTP Server (src/server.py)
                                                       │
                         Battery Manager ──────────────┤──► llama2.c (runq.exe / runomp.exe)
                         (src/battery_manager.py)      │
                                                       ▼
                                           SQLite Cache & Analytics (src/database.py)
                                                       │
                                                       ▼
                                           Teacher Dashboard (static/teacher.html)
```

## Runtime Stack
- **C Inference Engine**: `karpathy/llama2.c` (MIT), compiled with WinLibs MinGW-W64 GCC 16.2.0 (`-Ofast -fopenmp -march=native`), `win.c`/`win.h` patched for GCC 15+.
- **Python Backend**: Python 3.12 stdlib (`http.server`, `sqlite3`, `queue`, `threading`, `subprocess`), optional `psutil` for live battery telemetry.
- **ML / Tokenizer Tooling**: `sentencepiece`, `torch`, `numpy` (used offline for training/export/eval only; runtime inference is pure C + stdlib).
- **Frontend**: Vanilla HTML/CSS/JS (`static/index.html`, `static/teacher.html`), zero external CDNs.
