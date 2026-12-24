---
phase: 2
plan: 2
wave: 2
depends_on: [1]
---

# Plan 2.2: Tiny Science Model Training & Model-Alone vs Retrieval Evaluation

## Objective
Train a tiny syllabus-specific Llama-2-architecture model on the expanded Class 6–8 English Science corpus, export it to `llama2.c` `.bin` format (FP32 + INT8 `Q8_0`), and evaluate **model alone** vs **model + textbook retrieval** on the fixed 50-question evaluation set.

## Context
- `.gsd/SPEC.md`
- `.gsd/ROADMAP.md`
- `llama2.c/model.py`
- `llama2.c/export.py`
- `src/science_corpus.py`
- `src/retrieval.py`
- `scripts/quantize_bin_to_q80.py`

## Tasks

<task type="auto">
  <name>Train tiny Llama-2 Science model and export to FP32 + INT8</name>
  <files>scripts/train_science_model.py, data/models/science_tiny_fp32.bin, data/models/science_tiny_q80.bin</files>
  <action>
    Write `scripts/train_science_model.py` reusing Karpathy's `llama2.c/model.py` (`Transformer`, `ModelArgs`) and `export.py` (`legacy_export` / `version2_export`). Use a CPU-friendly tiny config (e.g., `dim=128`, `n_layers=4`, `n_heads=4`, `max_seq_len=128`) trained on the custom `data/science_spm.model` vocabulary over `data/science_corpus.txt` formatted as short Q&A + textbook passages. Train for a bounded number of steps until loss clearly decreases, export `science_tiny_fp32.bin` and `science_tiny_q80.bin`, and verify `llama2.c/runq.exe` loads and generates output using the custom tokenizer binary exported from `science_spm.model`.
  </action>
  <verify>Run `python scripts/train_science_model.py` and confirm training loss decreases, both `.bin` files exist with non-zero sizes, and `q80` is smaller than `fp32`.</verify>
  <done>Tiny syllabus-specific Llama-2 model trained and exported to `llama2.c` FP32 and INT8 `Q8_0` formats.</done>
</task>

<task type="auto">
  <name>Evaluate model-alone vs model+retrieval on 50 science questions</name>
  <files>benchmarks/eval_accuracy.py, benchmarks/retrieval_vs_model.json</files>
  <action>
    Create `benchmarks/eval_accuracy.py` that evaluates the fixed 50 Class 6–8 English Science questions (`data/eval_50_questions.json`) under two modes:
    1. **Model alone** (tiny Science model output with no retrieved passage).
    2. **Model + textbook retrieval** (TF-IDF top-1 passage + Grade/Chapter/Page citation grounded response).
    Score both honestly using keyword recall (%) and exact chapter citation accuracy (%). Save real results to `benchmarks/retrieval_vs_model.json` without fabricating scores.
  </action>
  <verify>Run `python benchmarks/eval_accuracy.py` and verify `benchmarks/retrieval_vs_model.json` contains real scores for all 50 questions in both modes.</verify>
  <done>Empirical model-alone vs model+retrieval evaluation recorded for all 50 science questions.</done>
</task>

<task type="auto">
  <name>Update docs, run regression tests, and mark Phase 2 complete</name>
  <files>README.md, LEARNING.md, CHANGELOG.md, .gsd/ROADMAP.md, .gsd/REQUIREMENTS.md, .gsd/STATE.md</files>
  <action>
    Update `README.md`, `LEARNING.md`, and `CHANGELOG.md` with the exact measured tokenizer comparison, tiny science model training loss/size, and model-alone vs retrieval accuracy numbers. Re-run `python tests/test_all.py -v` to confirm zero regressions. Mark Phase 2 complete in `.gsd/ROADMAP.md`, update `REQ-03`–`REQ-05` in `.gsd/REQUIREMENTS.md`, and update `.gsd/STATE.md`.
  </action>
  <verify>Run `python tests/test_all.py -v` and confirm all tests pass (`exit code 0`).</verify>
  <done>Phase 2 verified, documented with real metrics, and zero regressions.</done>
</task>

## Success Criteria
- [ ] Tiny Science model trained on `llama2.c/model.py` and exported to FP32 + INT8.
- [ ] Real 50-question accuracy comparison saved to `benchmarks/retrieval_vs_model.json`.
- [ ] Automated test suite passes with zero regressions.
