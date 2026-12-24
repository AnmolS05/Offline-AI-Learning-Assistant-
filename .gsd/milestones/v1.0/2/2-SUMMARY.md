# Plan 2.2 Summary — Tiny Science Model Training & Model-Alone vs Retrieval Evaluation

- **Status**: Complete
- **Tiny Science Model** (`scripts/train_science_model.py`, `benchmarks/science_model_training.json`):
  - Architecture: `dim=128`, `n_layers=4`, `n_heads=4`, `max_seq_len=96`, `vocab_size=1024`, **`935,040` params**
  - Training: 120 steps on 5,169 tokens in `10.28 s` (`loss: 6.9465 → 3.4381`)
  - Exports: `science_tiny_fp32.bin` (`3.579 MB`), `science_tiny_q80.bin` (`1.007 MB`, **3.55× smaller**, max error `0.000933`), `data/science_tokenizer.bin` (fixed `len==0` token bug that caused `fread` failure in `runq.c`).
  - Native `runq.exe` smoke test: **`466.67 tok/s`**.
- **50-Question Accuracy Evaluation** (`benchmarks/retrieval_vs_model.json`):
  - Model alone (`runq.exe` + `science_tiny_q80.bin`): **`8.33%`** avg keyword recall
  - Model + textbook retrieval (TF-IDF + citation): **`86.0%`** exact chapter top-1 match, **`93.27%`** avg keyword recall
