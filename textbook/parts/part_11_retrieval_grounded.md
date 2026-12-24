# PART 11 — Information Retrieval and Grounded Answers

## Chapter 11.1 — Inside `src/retrieval.py` (Pure-Python TF-IDF)
Instead of installing heavy ML search libraries, `src/retrieval.py` uses only Python's standard library (`math`, `re`, `collections.Counter`).
1. **`tokenize_text(text)`**: Lowercases, strips punctuation via regex `[a-z0-9]+`, and drops `STOPWORDS` (`"the"`, `"is"`, `"what"`, etc.) and 1-letter tokens.
2. **`IDF` (Inverse Document Frequency)**: Rare science words (like `"chlorophyll"`) get a *higher* weight than common words:
   $$\text{idf}(t) = \ln\!\left(\frac{1 + N}{1 + \text{df}(t)}\right) + 1.0$$
3. **`_vectorize(tokens)`**: Computes TF × IDF for each token.
4. **`retrieve(query, top_k=2)`**: Scores every passage using `_cosine(q_vec, d_vec)` and sorts descending.
5. **`format_citation(passage)`**: Formats `"Class {grade} Science, Ch. '{chapter}', p. {page}"`.

## Chapter 11.2 — Why Retrieval Beats a Tiny Model Alone
From `benchmarks/retrieval_vs_model.json` on the 50 Class 6–8 Science questions:
- **Tiny model alone (`runq.exe` + `science_tiny_q80.bin`)**: **`8.33%`** avg keyword recall.
- **Model + TF-IDF textbook retrieval**: **`86.0%`** exact chapter top-1 match, **`93.27%`** avg keyword recall!

**Important honesty note**: Keyword recall measures whether expected science terms appear in the answer — it is *not* equivalent to general open-ended comprehension accuracy.
