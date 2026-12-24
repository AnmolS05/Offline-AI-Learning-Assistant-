# REQUIREMENTS.md

| ID | Requirement | Source | Status |
|----|-------------|--------|--------|
| REQ-01 | Clone, study, and build `karpathy/llama2.c` (FP32 & INT8) with OpenMP | ep-4.pdf §2, §4 | Complete |
| REQ-02 | Benchmark 15M and 42M models (FP32 vs INT8, tok/s, peak RAM) | ep-4.pdf §4, §6 | Complete |
| REQ-03 | Fixed 50-question Class 6–8 English Science evaluation dataset | ep-4.pdf §4 | Complete |
| REQ-04 | Custom English Science SentencePiece tokenizer vs Llama 2 tokenizer | ep-4.pdf §2, §5, §6 | Complete |
| REQ-05 | Small syllabus-specific model + textbook retrieval with source citations | ep-4.pdf §5, §6 | Complete |
| REQ-06 | CPU inference optimization (`mmap`, OpenMP, thread tuning, profiling) | ep-4.pdf §5, §6 | Complete |
| REQ-07 | Battery-aware inference mode (threads + max answer length) | ep-4.pdf §5, §6 | Complete |
| REQ-08 | Offline classroom server with queue, SSE streaming, disconnect handling | ep-4.pdf §5, §6 | Complete |
| REQ-09 | SQLite answer cache, question normalization, per-student progress tracking | ep-4.pdf §5, §6 | Complete |
| REQ-10 | Teacher dashboard with chapter progress, cache metrics, answer flagging | ep-4.pdf §3, §5, §7 | Complete |
| REQ-11 | Complete `README.md`, `LEARNING.md`, and `CHANGELOG.md` | Prompt & GEMINI.md | Complete |
