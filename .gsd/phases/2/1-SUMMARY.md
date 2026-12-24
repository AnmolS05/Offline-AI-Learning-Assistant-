# Plan 2.1 Summary — Science Corpus Expansion & Real Llama 2 vs Custom SentencePiece Comparison

- **Status**: Complete
- **Corpus**: Expanded all 15 Class 6–8 English Science chapters to **15,531 chars** (`data/science_corpus.json`, `data/science_corpus.txt`) + fixed 50-question eval set (`data/eval_50_questions.json`).
- **Real Tokenizer Benchmark** (`benchmarks/tokenizer_comparison.json`):
  - Default Llama 2 (`llama2.c/tokenizer.model`, `32,000` vocab): `8.88` avg tokens/question | `27.88` avg tokens/sentence
  - Custom Science BPE (`512` vocab): `12.54` avg tokens/question | `45.59` avg tokens/sentence
  - Custom Science BPE (`1024` vocab): **`9.10`** avg tokens/question (`-2.48%` vs 32k, with a **31.25× smaller** embedding table) | `34.03` avg tokens/sentence
