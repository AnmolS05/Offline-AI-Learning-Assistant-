# PART 5 — Artificial Intelligence From Zero

> **What is inside a Language Model? No magic — just numbers, patterns, and attention.**

---

## Chapter 5.1 — AI vs ML vs Deep Learning

- **AI (Artificial Intelligence)**: Any computer program that mimics human thinking (even simple `if/else` rules).
- **ML (Machine Learning)**: Programs that *learn patterns from data* instead of being hand-coded.
- **Deep Learning**: ML using giant stacks of simple math units (**neural networks**).

**Training vs Inference**:
- **Training** = studying for the exam (adjusting weights using `scripts/train_science_model.py`).
- **Inference** = taking the exam (using fixed weights to answer questions via `llama2.c/runq.exe`).

---

## Chapter 5.2 — Tokens, Embeddings & Transformers

1. **Tokens**: Text is chopped into pieces (words or subwords). Each piece gets an ID number.
2. **Embeddings**: Each ID looks up a row of numbers (a vector) describing its meaning.
3. **Transformer** (`llama2.c/model.py`):
   - **Self-Attention (Q, K, V)**: Every token asks a **Query (Q)**, compares it against every earlier token's **Key (K)**, and collects weighted **Values (V)**. That lets the model connect `"it"` back to `"photosynthesis"`.
   - **RMSNorm**: Keeps numbers from exploding or vanishing.
   - **RoPE (Rotary Positional Embedding)**: Tells the model *where* each word sits in the sentence.
   - **Feed-Forward Network (FFN)**: Processes the gathered context to predict the next token.
4. **Softmax & Autoregressive Generation**: Converts raw scores into probabilities, picks the next token, appends it to the sentence, and repeats!

---

## Chapter 5.3 — Why Small Models Hallucinate (And How We Fix It)

A **hallucination** is when an AI confidently invents a wrong fact. Our tiny 935K-parameter model only knows 5,169 training tokens — so **by itself**, it scored just **`8.33%`** keyword recall on our 50 science questions.

When we pair it with **TF-IDF textbook retrieval** (`src/retrieval.py`), it cites the exact Grade, Chapter, and Page and jumps to **`93.27%`** keyword recall (`86.0%` exact chapter top-1 match)!
