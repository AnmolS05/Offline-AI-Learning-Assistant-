---
phase: 2
plan: 1
wave: 1
---

# Plan 2.1: Science Corpus Expansion & Real Llama 2 vs Custom SentencePiece Tokenizer Comparison

## Objective
Expand the openly authored Class 6–8 English Science corpus to cover enough rich textbook text for meaningful subword training, and compare the **actual** default Llama 2 SentencePiece tokenizer (`llama2.c/tokenizer.model`) against a custom-trained English Science SentencePiece tokenizer on the fixed 50-question evaluation set.

## Context
- `.gsd/SPEC.md`
- `.gsd/ROADMAP.md`
- `src/science_corpus.py`
- `src/tokenizer_eval.py`
- `llama2.c/tokenizer.model`
- `data/eval_50_questions.json`

## Tasks

<task type="auto">
  <name>Expand Class 6–8 Science corpus and validate 50-question eval set</name>
  <files>src/science_corpus.py, data/science_corpus.json, data/eval_50_questions.json, data/science_corpus.txt</files>
  <action>
    Keep all 15 core Class 6–8 Science chapters and the exact 50-question evaluation set in `src/science_corpus.py`. Expand each chapter's textbook text with additional factual, curriculum-aligned sentences (covering definitions, examples, mechanisms, and units) so the corpus is rich enough for both SentencePiece BPE training and tiny-LM pretraining. Regenerate `data/science_corpus.json`, `data/eval_50_questions.json`, and `data/science_corpus.txt`. Do not copy copyrighted textbook pages.
  </action>
  <verify>Run `python -c "import json; c=json.load(open('data/science_corpus.json')); q=json.load(open('data/eval_50_questions.json')); assert len(c)>=15 and sum(len(x['text']) for x in c)>12000 and len(q)==50; print('OK', len(c), sum(len(x['text']) for x in c), len(q))"`</verify>
  <done>Expanded Class 6–8 Science corpus (>12,000 chars) and fixed 50-question eval set verified on disk.</done>
</task>

<task type="auto">
  <name>Benchmark real Llama 2 tokenizer vs custom Science SentencePiece tokenizer</name>
  <files>src/tokenizer_eval.py, data/science_spm.model, data/science_spm.vocab, benchmarks/tokenizer_comparison.json</files>
  <action>
    Update `src/tokenizer_eval.py` to load the **actual** `llama2.c/tokenizer.model` with `sentencepiece.SentencePieceProcessor` (replacing the earlier heuristic approximation). Train custom BPE SentencePiece models on `data/science_corpus.txt` (testing appropriate `vocab_size` values that fit the corpus, e.g. 512, 1024). Compare avg tokens/question and avg tokens/sentence across the 50 evaluation questions and corpus passages. Save honest measured metrics (including `%` reduction or increase) to `benchmarks/tokenizer_comparison.json`.
  </action>
  <verify>Run `python src/tokenizer_eval.py` and verify `benchmarks/tokenizer_comparison.json` records `baseline_mode: "llama2-default-32k"` and numeric token averages for both tokenizers.</verify>
  <done>Real Llama 2 vs custom SentencePiece comparison completed and saved with exact measured numbers.</done>
</task>

## Success Criteria
- [ ] Expanded openly authored Class 6–8 Science corpus (>12,000 chars) saved.
- [ ] Fixed 50-question eval dataset validated.
- [ ] Real `llama2.c/tokenizer.model` compared against custom SentencePiece tokenizer in `benchmarks/tokenizer_comparison.json`.
