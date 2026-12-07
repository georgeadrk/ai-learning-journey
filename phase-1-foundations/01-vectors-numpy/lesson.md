# Lesson 01: Vectors & NumPy

> **Big idea:** AI models can't see pictures or read words. They only work with **lists of numbers**. Learn to think in vectors and you've learned the native language of AI.

⏱️ About 2 hours in total. Split it into sections on short days (each ✅ is a good stopping point).

---

## 1. Why vectors? (≈10 min)

Everything an AI system handles gets turned into numbers first:

| Thing | As a vector |
|---|---|
| A house | `[size_m2, bedrooms, age_years]` → `[120, 3, 15]` |
| A 28×28 grayscale image | 784 pixel brightnesses → `[0, 0, 0.3, 0.9, …]` |
| A word in an LLM | hundreds to thousands of learned numbers, called an **embedding** |
| A movie | `[action, romance, comedy]` → `[0.9, 0.1, 0.4]` |

A **vector** is just an ordered list of numbers. Its **dimension** is how many numbers it has.

There are two ways to picture one, and you'll use both:
- **As a point** in space: `[3, 4]` is the point 3 right and 4 up.
- **As an arrow** from the origin to that point. It has a **direction** and a **length**.

> 💡 The key AI intuition: **similar things should have vectors that point in similar directions.** Search, recommendation systems and LLM embeddings all rely on this.

✅ *Stopping point*

---

## 2. Why NumPy and not Python lists? (≈15 min)

Try this in Python:

```python
a = [1, 2, 3]
b = [4, 5, 6]
print(a + b)   # [1, 2, 3, 4, 5, 6]   ← it glued the lists together!
print(a * 2)   # [1, 2, 3, 1, 2, 3]   ← repeated, not multiplied
```

Python lists are containers, not math objects. **NumPy** arrays behave like real vectors:

```python
import numpy as np
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(a + b)   # [5 7 9]    ← element-wise addition
print(a * 2)   # [2 4 6]    ← scalar multiplication
print(a * b)   # [4 10 18]  ← element-wise product
print(a.shape) # (3,)       ← a 1-D array with 3 elements
```

NumPy is also **much faster** (often 10–100×). It runs loops in optimized C code instead of Python, which is called **vectorization**. Real models do billions of these operations, so this matters a lot.

Useful things to try in a Python shell:

```python
np.zeros(5)            # [0. 0. 0. 0. 0.]
np.ones(3)             # [1. 1. 1.]
np.arange(0, 10, 2)    # [0 2 4 6 8]
np.random.rand(3)      # 3 random numbers in [0, 1)
a.sum(), a.mean(), a.max()
a[0], a[-1], a[1:]     # indexing & slicing work like lists
```

✅ *Stopping point*

---

## 3. Length of a vector: the norm (≈15 min)

How long is the arrow `[3, 4]`? Use Pythagoras: √(3² + 4²) = √25 = **5**.

This works in any number of dimensions. The **L2 norm** (Euclidean length) is:

$$\|\mathbf{a}\| = \sqrt{a_1^2 + a_2^2 + \dots + a_n^2}$$

In NumPy: `np.sqrt(np.sum(a ** 2))`, or the built-in `np.linalg.norm(a)`.

**Distance** between two points is the length of the vector between them: `‖a − b‖`.

✅ *Stopping point*

---

## 4. The dot product: the most important operation in AI (≈25 min)

The **dot product** multiplies matching elements and adds them up:

$$\mathbf{a} \cdot \mathbf{b} = a_1 b_1 + a_2 b_2 + \dots + a_n b_n$$

```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
np.dot(a, b)   # 1*4 + 2*5 + 3*6 = 32
a @ b          # same thing; @ is Python's operator for this
```

### Why it matters: the geometric meaning

There's a second, equivalent formula:

$$\mathbf{a} \cdot \mathbf{b} = \|\mathbf{a}\| \, \|\mathbf{b}\| \cos\theta$$

where θ is the angle between the two arrows. So the dot product tells you **how much two vectors point the same way**:

| Angle θ | cos θ | Dot product | Meaning |
|---|---|---|---|
| 0° | 1 | large positive | same direction → **very similar** |
| 90° | 0 | 0 | perpendicular → **unrelated** |
| 180° | −1 | large negative | opposite → **opposites** |

### Where you'll see it again
- **Neurons:** a neuron computes `w · x + b`, a dot product of its weights with the input. A neural network is millions of dot products.
- **Attention in transformers** (Phase 4): "how relevant is word A to word B?" is computed with dot products.
- **Search & recommendations:** "which item is most similar to this one?"

✅ *Stopping point*

---

## 5. Cosine similarity (≈15 min)

The plain dot product depends on length. A longer vector gives a bigger number even if the direction is the same. Often we only care about **direction**, so we divide the lengths out:

$$\text{cosine\_similarity}(\mathbf{a}, \mathbf{b}) = \frac{\mathbf{a} \cdot \mathbf{b}}{\|\mathbf{a}\| \, \|\mathbf{b}\|} = \cos\theta$$

It is always between −1 and 1. Example: `[1, 1]` and `[10, 10]` have cosine similarity **1.0**. They point the same way, even though one is 10× longer.

This is exactly how many AI search systems find "documents similar to your question": embed both as vectors, then compare cosine similarity.

✅ *Stopping point*

---

## 6. Sneak peek: matrices = many vectors at once (≈10 min)

Stack vectors as rows and you get a **matrix**, a 2-D array:

```python
movies = np.array([
    [0.9, 0.1, 0.4],   # movie 0
    [0.2, 0.8, 0.3],   # movie 1
    [0.8, 0.0, 0.7],   # movie 2
])
movies.shape   # (3, 3) → 3 rows (movies), 3 columns (features)

user = np.array([1.0, 0.0, 0.5])
movies @ user  # → 3 dot products at once, one score per movie!
```

`matrix @ vector` = the dot product of **every row** with the vector, all in one fast operation. Remember this. It's literally what a neural network layer does (Lesson 02).

✅ *Stopping point*

---

## 🧪 Exercises

Open `exercises.py`, fill in every `TODO`, then run:

```powershell
python phase-1-foundations/01-vectors-numpy/exercises.py
```

It tells you which exercises pass. **Don't look up solutions online.** If you're stuck for more than 15 minutes, re-read the matching section above, then ask Claude for a *hint* (not the answer).

## 📝 Reflection (write in `notes.md`, in your own words)
1. Explain the dot product to a friend who's never heard of it, using one everyday example.
2. Why might cosine similarity be better than the dot product for comparing two documents of very different lengths?
3. What does `matrix @ vector` compute, and why is it useful?

## 🚀 Stretch challenges (long days)
1. **Speed test:** time your loop-based `dot_loop` against `np.dot` on vectors of length 1,000,000 (use the `time` module). How many times faster is NumPy?
2. **Mini movie recommender:** in `projects/00-movie-recommender/`, make ~10 movies with hand-picked feature vectors (genres, mood, era…). Let a user rate 3 movies, build their "taste vector" as a weighted average, and recommend the top 3 unseen movies by cosine similarity.
3. **Visualize:** use matplotlib to draw 2-D vectors as arrows (`plt.quiver`) and show how the angle between them relates to their cosine similarity.
4. **Watch:** 3Blue1Brown, *Essence of Linear Algebra*, chapters 1 & 9 (vectors, dot products).
