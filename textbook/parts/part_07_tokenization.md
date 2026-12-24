# PART 7 — Tokenization and SentencePiece

## Chapter 7.1 — How BPE Works (Step by Step)
Computers only understand numbers, not letters. **Byte Pair Encoding (BPE)** repeatedly merges the most common neighboring pair of characters into a new token ID:
1. Start with individual characters: `p h o t o s y n t h e s i s`
2. Most common pair merges first: `p h` → `ph`, `t h` → `th`, `t i` → `ti`
3. Repeat until you reach your target **vocabulary size** (`vocab_size`).

## Chapter 7.2 — Real Benchmark: `src/tokenizer_eval.py`
We compared the **real default Llama 2 tokenizer** (`llama2.c/tokenizer.model`, `32,000` vocab) against two custom SentencePiece BPE models trained on `data/science_corpus.txt` (`benchmarks/tokenizer_comparison.json`):

| Tokenizer | Vocab Size | Avg Tokens / Question | Avg Tokens / Sentence | Note |
|-----------|------------|-----------------------|-----------------------|------|
| Llama 2 default | `32,000` | **`8.88`** | **`27.88`** | Baseline |
| Custom Science BPE | `512` | `12.54` (`-41.22%`) | `45.59` (`-63.52%`) | Too small — splits rare words |
| Custom Science BPE | **`1,024`** | **`9.10`** (`-2.48%`) | `34.03` (`-22.06%`) | **31.25× smaller vocab table!** |

*(Earlier in Phase 1/2 notes, `vocab_size=256` yielded `19.22` tokens/question — proving that a smaller vocabulary is **not** automatically better; vocab size and corpus size must scale together!)*

## Chapter 7.3 — Exporting to `data/science_tokenizer.bin`
`scripts/train_science_model.py` calls `export_tokenizer_bin()` to convert `science_spm.model` into the binary format `llama2.c/runq.c` expects (`max_token_length`, then `[score: float32, len: uint32, bytes]`).
**Real debugging catch**: Keeping `"<s>"` and `"</s>"` non-empty prevented `fread(ptr, 0, 1, file)` from failing with `failed read` on MinGW.
