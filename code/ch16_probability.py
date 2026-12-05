"""Chapter 16 lab: probability, conditional probability and Bayes' rule.

Run:  python3 ch16_probability.py
Standard library only.
"""
import math
import random
from itertools import product

# ---- 1. Two dice: counting outcomes ------------------------------------
S = list(product(range(1, 7), repeat=2))
A = [s for s in S if s[0] + s[1] == 7]
B = [s for s in S if s[0] == 6]
AB = [s for s in S if s in A and s in B]
AuB = [s for s in S if s in A or s in B]
n = len(S)
print(f"outcomes: {n}; P(sum 7) = {len(A)}/{n} = {len(A) / n:.4f}; P(first is 6) = {len(B)}/{n}")
print(f"P(A and B) = {len(AB)}/{n}; P(A or B) = {len(AuB)}/{n} = {len(AuB) / n:.4f};"
      f" P(A) + P(B) - P(A and B) = {(len(A) + len(B) - len(AB)) / n:.4f}")
print(f"P(A | B) = P(A and B)/P(B) = {len(AB) / len(B):.4f}; independent? "
      f"P(A) P(B) = {len(A) / n * len(B) / n:.4f} vs P(A and B) = {len(AB) / n:.4f}")
C = [s for s in S if s[0] + s[1] == 11]
print(f"P(sum 11) = {len(C)}/{n}; P(sum 11 | first is 6) = "
      f"{len([s for s in C if s[0] == 6]) / len(B):.4f}")

# ---- 2. Counting -------------------------------------------------------
print("C(8,2) =", math.comb(8, 2), " sum of C(8,k) =", sum(math.comb(8, k) for k in range(9)),
      " 2^8 =", 2 ** 8)
print("orderings of 4 distinct symbols:", math.factorial(4),
      " ways to choose 3 of 10 channels:", math.comb(10, 3))

# ---- 3. Independent bit errors -----------------------------------------
p = 0.1
print(f"p = {p}: all 8 bits correct = {(1 - p) ** 8:.4f}; at least one error = {1 - (1 - p) ** 8:.4f}")
print(f"BER 1e-3, 1000-bit packet: packet error rate = {1 - (1 - 1e-3) ** 1000:.4f}")

# ---- 4. Binary symmetric channel and Bayes' rule -----------------------
for p1 in (0.5, 0.2):
    pr1 = p1 * (1 - p) + (1 - p1) * p
    post = p1 * (1 - p) / pr1
    print(f"P(sent 1) = {p1}: P(received 1) = {pr1:.4f}; P(sent 1 | received 1) = {post:.4f}")

# ---- 5. Three-fold repetition with majority vote -----------------------
exact = 3 * p ** 2 * (1 - p) + p ** 3
rng = random.Random(1)
trials = 200000
wrong = sum(1 for _ in range(trials) if sum(rng.random() < p for _ in range(3)) >= 2)
print(f"majority of 3, p = {p}: exact error {exact:.4f}; simulated {wrong / trials:.4f}"
      f" ({trials} trials)")
