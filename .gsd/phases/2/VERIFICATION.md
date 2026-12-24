## Phase 2 Verification

### Must-Haves
- [x] Expanded Class 6–8 Science corpus (>12,000 chars) & 50-question eval set — VERIFIED (`15,531` chars, `50` questions)
- [x] Real `llama2.c/tokenizer.model` vs custom Science SentencePiece comparison — VERIFIED (`benchmarks/tokenizer_comparison.json`)
- [x] Tiny Llama-2 Science model trained & exported to FP32 + INT8 `Q8_0` — VERIFIED (`3.579 MB` → `1.007 MB`, runs in `runq.exe` at `466.67 tok/s`)
- [x] Model-alone vs model+retrieval scored honestly on 50 questions — VERIFIED (`8.33%` vs `93.27%` keyword recall in `benchmarks/retrieval_vs_model.json`)
- [x] Regression tests pass — VERIFIED (`tests/test_all.py`)

### Verdict: PASS
