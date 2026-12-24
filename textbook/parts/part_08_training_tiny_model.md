# PART 8 — Training the Tiny Science Language Model

## Chapter 8.1 — Walking Through `scripts/train_science_model.py`
Instead of writing a Transformer from scratch, this script cleanly reuses `llama2.c/model.py` (`ModelArgs`, `Transformer`) and `llama2.c/export.py` (`legacy_export`, `version2_export`).

### Exact Architecture (`benchmarks/science_model_training.json`)
- `vocab_size`: `1024` (matches `data/science_spm.model`)
- `dim`: `128`
- `n_layers`: `4`
- `n_heads`: `4` (`n_kv_heads=4`)
- `max_seq_len`: `96`
- **Total parameters**: **`935,040`** (~0.94M params)

### Training Loop (Lines 93–108)
1. Randomly pick `batch_size=8` chunks of `96` tokens (`x`) and the shifted next-token targets (`y`).
2. **Forward pass**: `model(x, y)` predicts next tokens and computes cross-entropy loss (`model.last_loss`).
3. **Backward pass**: `loss.backward()` computes gradients for every parameter.
4. **Clip & update**: `clip_grad_norm_(..., 1.0)` prevents exploding gradients; `AdamW(lr=3e-3)` updates weights.

### Real Measured Results
- **Training data**: `5,169` tokens
- **Steps**: `120` in **`10.28 s`** on CPU
- **Loss**: **`6.9465 → 3.4381`**
- **Exported checkpoints**:
  - `data/models/science_tiny_fp32.bin`: **`3.579 MB`**
  - `data/models/science_tiny_q80.bin`: **`1.007 MB`** (**`3.55×` smaller**)
- **Native `runq.exe` speed**: **`466.67 tok/s`**
