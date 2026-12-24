# PART 6 — Building the Science Knowledge Base

## Chapter 6.1 — Inside `src/science_corpus.py`

Our project adapts `ep-4.pdf` from Kannada to **English-medium Class 6–8 Science**.
`src/science_corpus.py` holds two Python lists:
1. **`CORPUS`**: **15** original science passages (`15,531` chars total in `data/science_corpus.txt`), each with metadata:
   - `grade` (6, 7, or 8)
   - `chapter` (e.g., *Nutrition in Plants*)
   - `topic`
   - `page` (textbook page number for exact citations)
   - `text` (the actual science content)
2. **`EVAL_QUESTIONS`**: **50** test questions (`data/eval_50_questions.json`) used to score both retrieval and the tiny language model fairly.

`save_datasets(root)` exports both lists to `data/science_corpus.json`, `data/science_corpus.txt`, and `data/eval_50_questions.json`.

### Honest Dataset Limitations
- 15 short passages (~15.5 KB) is great for an educational prototype, but far smaller than a full state textbook.
- Both our tokenizer evaluation and our retrieval evaluation share this same 50-question set, so numbers reflect **dataset-specific performance**, not general science mastery across all possible questions.
