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
