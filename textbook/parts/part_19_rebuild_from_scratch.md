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
