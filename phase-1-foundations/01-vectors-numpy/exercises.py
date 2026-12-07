"""
Lesson 01 — Vectors & NumPy: Exercises

Fill in every TODO (replace `raise NotImplementedError` with your code).
Run this file to check your work:

    python phase-1-foundations/01-vectors-numpy/exercises.py

Rules:
  - Exercises 1-3: use plain Python only (loops, math module). No NumPy.
    The point is to understand what NumPy does for you.
  - Exercises 4+: use NumPy, and try NOT to write any Python loops.
"""

import math

import numpy as np


# ---------------------------------------------------------------------------
# Part A: by hand, plain Python (understand the math)
# ---------------------------------------------------------------------------

def dot_loop(a, b):
    """Exercise 1: Return the dot product of two lists of numbers.

    Example: dot_loop([1, 2, 3], [4, 5, 6]) -> 32
    Assume a and b have the same length.
    """
    # TODO
    raise NotImplementedError


def norm_loop(a):
    """Exercise 2: Return the L2 norm (length) of a list of numbers.

    Example: norm_loop([3, 4]) -> 5.0
    Hint: you can reuse dot_loop! What is a · a?
    """
    # TODO
    raise NotImplementedError


def cosine_similarity_loop(a, b):
    """Exercise 3: Return the cosine similarity of two lists of numbers.

    Example: cosine_similarity_loop([1, 0], [0, 1]) -> 0.0
    Use your functions from exercises 1 and 2.
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Part B: NumPy, no loops (how it's done in practice)
# ---------------------------------------------------------------------------

def cosine_similarity(a, b):
    """Exercise 4: Same as exercise 3, but a and b are NumPy arrays.

    Use NumPy operations only (np.dot or @, np.linalg.norm, ...).
    """
    # TODO
    raise NotImplementedError


def distance(a, b):
    """Exercise 5: Return the Euclidean distance between points a and b.

    Example: distance(np.array([0, 0]), np.array([3, 4])) -> 5.0
    """
    # TODO
    raise NotImplementedError


def normalize(a):
    """Exercise 6: Return a vector with the SAME direction as a, but length 1.

    This is called a "unit vector". Example: [3, 4] -> [0.6, 0.8]
    Hint: what do you divide by?
    """
    # TODO
    raise NotImplementedError


def scores(matrix, v):
    """Exercise 7: Return the dot product of EVERY ROW of `matrix` with `v`.

    matrix has shape (n, d), v has shape (d,). Return shape (n,).
    One line, no loops. (Re-read section 6 of the lesson!)
    """
    # TODO
    raise NotImplementedError


def most_similar(matrix, query):
    """Exercise 8: Return the INDEX of the row in `matrix` with the highest
    cosine similarity to `query`.

    Challenge: do it without a Python loop.
    Hints:
      - np.linalg.norm(matrix, axis=1) gives the length of every row.
      - np.argmax(arr) gives the index of the largest element.
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Checker: don't edit below this line
# ---------------------------------------------------------------------------

def _check():
    import sys
    sys.stdout.reconfigure(encoding="utf-8")  # so the emoji print on Windows
    close = math.isclose
    tests = [
        ("1. dot_loop", lambda: dot_loop([1, 2, 3], [4, 5, 6]) == 32
            and dot_loop([1, -1], [1, 1]) == 0),
        ("2. norm_loop", lambda: close(norm_loop([3, 4]), 5.0)
            and close(norm_loop([1, 1, 1, 1]), 2.0)),
        ("3. cosine_similarity_loop", lambda: close(cosine_similarity_loop([1, 0], [0, 1]), 0.0, abs_tol=1e-9)
            and close(cosine_similarity_loop([1, 1], [10, 10]), 1.0)
            and close(cosine_similarity_loop([1, 2], [-1, -2]), -1.0)),
        ("4. cosine_similarity", lambda: close(cosine_similarity(np.array([1, 2, 3]), np.array([2, 4, 6])), 1.0)
            and close(cosine_similarity(np.array([1, 0, 0]), np.array([0, 0, 5])), 0.0, abs_tol=1e-9)),
        ("5. distance", lambda: close(distance(np.array([0, 0]), np.array([3, 4])), 5.0)
            and close(distance(np.array([1, 1, 1]), np.array([1, 1, 1])), 0.0, abs_tol=1e-9)),
        ("6. normalize", lambda: np.allclose(normalize(np.array([3.0, 4.0])), [0.6, 0.8])
            and close(np.linalg.norm(normalize(np.array([5.0, -2.0, 7.0]))), 1.0)),
        ("7. scores", lambda: np.allclose(scores(np.array([[1, 0], [0, 1], [2, 3]]), np.array([4, 5])), [4, 5, 23])),
        ("8. most_similar", lambda: most_similar(
            np.array([[0.9, 0.1, 0.4], [0.2, 0.8, 0.3], [10.0, 1.0, 9.0], [0.0, 0.1, 0.9]]),
            np.array([1.0, 0.0, 1.0])) == 2
            and most_similar(np.array([[100.0, 0.0], [1.0, 1.0]]), np.array([1.0, 1.2])) == 1),
    ]

    passed = 0
    for name, test in tests:
        try:
            ok = bool(test())
            status = "✅ PASS" if ok else "❌ FAIL (wrong answer)"
        except NotImplementedError:
            ok, status = False, "⬜ TODO"
        except Exception as e:  # show real errors so you can debug them
            ok, status = False, f"💥 ERROR: {type(e).__name__}: {e}"
        passed += ok
        print(f"{status:<28} {name}")

    print(f"\n{passed}/{len(tests)} exercises passing.")
    if passed == len(tests):
        print("🎉 All done! Write your reflections in notes.md, then commit & push.")


if __name__ == "__main__":
    _check()
