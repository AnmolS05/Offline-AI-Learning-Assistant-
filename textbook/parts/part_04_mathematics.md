# PART 4 — Mathematics Behind the Project

> **No intimidating symbols without plain English and a solved number example.**

---

## Chapter 4.1 — Vectors, Dot Product & Cosine Similarity (Used in `src/retrieval.py`)

A **vector** is just a list of numbers representing a sentence's word scores.
Suppose our tiny vocabulary is `[photosynthesis, plants, heat]`:
- Question vector $\mathbf{a} = [1, 1, 0]$
- Passage vector $\mathbf{b} = [2, 1, 0]$

### 1. Dot Product
Multiply matching numbers and add them up:
$$\mathbf{a} \cdot \mathbf{b} = (1 \times 2) + (1 \times 1) + (0 \times 0) = 3$$

### 2. Vector Magnitude (Length)
$$\|\mathbf{a}\| = \sqrt{1^2 + 1^2 + 0^2} = \sqrt{2} \approx 1.414$$
$$\|\mathbf{b}\| = \sqrt{2^2 + 1^2 + 0^2} = \sqrt{5} \approx 2.236$$

### 3. Cosine Similarity
$$\text{cosine}(\mathbf{a}, \mathbf{b}) = \frac{\mathbf{a} \cdot \mathbf{b}}{\|\mathbf{a}\| \times \|\mathbf{b}\|} = \frac{3}{1.414 \times 2.236} = \frac{3}{3.162} \approx 0.949$$
- `1.0` means **exact same direction** (perfect match!).
- `0.0` means **nothing in common**.
In `src/retrieval.py`, `TextbookRetriever._cosine()` computes this exact formula!

---

## Chapter 4.2 — Quantization Math (Used in `scripts/quantize_bin_to_q80.py`)

How do we shrink a 32-bit decimal number (**FP32**) into an 8-bit whole number (**INT8**, range `-127` to `+127`)?

For a group of weights $w$:
1. Find the biggest absolute value: $w_{\max} = \max(|w|)$.
2. Compute the **scale**: $s = \frac{w_{\max}}{127}$.
3. Convert each weight to an integer: $q = \text{round}\!\left(\frac{w}{s}\right)$.
4. To use it later (dequantize): $\hat{w} = q \times s$.

### Worked Example
Suppose a group has $w_{\max} = 2.54$:
- $s = 2.54 / 127 = 0.02$
- A weight $w = 1.27$ becomes $q = \text{round}(1.27 / 0.02) = \text{round}(63.5) = 64$.
- Reconstructed: $\hat{w} = 64 \times 0.02 = 1.28$.
- **Quantization error**: $|1.28 - 1.27| = 0.01$!

That tiny rounding difference is why `stories42M_q80.bin` shrinks from **`159.28 MB` → `42.27 MB`** (`3.77×` smaller) with almost no quality loss.

---

## Chapter 4.3 — Battery Runtime & Speedup Formulas

- **Speedup**:
  $$\text{Speedup} = \frac{\text{New tok/s}}{\text{Baseline tok/s}} = \frac{220.10}{75.01} = 2.93\times$$
- **Battery Runtime (analytical estimate in `src/battery_manager.py`)**:
  $$\text{Minutes} = \frac{\text{Battery Wh}}{\text{Power (W)}} \times 60$$
  - Normal (`18.0 W`): $(42 / 18.0) \times 60 = \mathbf{140.0\text{ min}}$ (`3.11` 45-min classes)
  - Battery (`10.5 W`): $(42 / 10.5) \times 60 = \mathbf{240.0\text{ min}}$ (`5.33` 45-min classes)
