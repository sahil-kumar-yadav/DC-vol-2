"""Chapter 14 lab: matrices, linear systems and a 2x2 MIMO link.

Run:  python3 ch14_matrices.py
Standard library only (matrices are lists of rows).
"""
import math


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))]
            for i in range(len(A))]


def matvec(A, x):
    return [sum(a * b for a, b in zip(row, x)) for row in A]


def transpose(A):
    return [list(r) for r in zip(*A)]


def det2(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def inv2(A):
    d = det2(A)
    return [[A[1][1] / d, -A[0][1] / d], [-A[1][0] / d, A[0][0] / d]]


def solve(A, b):
    """Gaussian elimination with row swaps."""
    n = len(A)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            M[r] = [a - f * b_ for a, b_ in zip(M[r], M[c])]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x


def show(M):
    return "[" + ", ".join("[" + ", ".join(f"{v:g}" for v in r) + "]" for r in M) + "]"


# ---- 1. Products -------------------------------------------------------
A = [[1, 2], [3, 4]]
B = [[0, 1], [1, 0]]
x = [5, 6]
print("A x      =", matvec(A, x))
print("A B      =", show(matmul(A, B)))
print("B A      =", show(matmul(B, A)), "(different: order matters)")
print("A^T      =", show(transpose(A)))
I2 = [[1, 0], [0, 1]]
print("A I      =", show(matmul(A, I2)))

# ---- 2. Determinant and inverse ----------------------------------------
print("det A    =", det2(A))
Ai = inv2(A)
print("A^-1     =", show(Ai))
print("A A^-1   =", show([[round(v, 12) + 0.0 for v in r] for r in matmul(A, Ai)]))
S = [[1, 2], [2, 4]]
print("det of [[1,2],[2,4]] =", det2(S), "(no inverse)")

# ---- 3. Linear systems -------------------------------------------------
print("2x + y = 5, x - y = 1 ->", [round(v, 6) for v in solve([[2, 1], [1, -1]], [5, 1])])
A3 = [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]
b3 = [8, -11, -3]
sol = solve(A3, b3)
print("3x3 system ->", [round(v, 6) + 0.0 for v in sol])
print("check A x  =", [round(v, 6) for v in matvec(A3, sol)], "vs b =", b3)

# ---- 4. Rotation matrices ----------------------------------------------


def rot(deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[c, -s], [s, c]]


p = [1.0, 0.0]
q = matvec(rot(30), p)
print(f"rotate (1,0) by 30 deg: ({q[0]:.4f}, {q[1]:.4f})")
RR = matmul(rot(30), rot(45))
R75 = rot(75)
print("R(30) R(45) vs R(75): max difference =",
      f"{max(abs(RR[i][j] - R75[i][j]) for i in range(2) for j in range(2)):.1e}")
print(f"det R = {det2(rot(30)):.4f}; R^T R = {show([[round(v, 12) + 0.0 for v in r] for r in matmul(transpose(rot(30)), rot(30))])}")

# ---- 5. A 2x2 MIMO link and zero forcing -------------------------------
H = [[1.0, 0.5], [0.4, 1.0]]
xs = [1.0, -1.0]
y = matvec(H, xs)
print("H x =", [round(v, 4) for v in y], " det H =", round(det2(H), 4))
print("H^-1 y =", [round(v, 4) for v in matvec(inv2(H), y)])
noise = [0.05, -0.05]
yn = [a + b for a, b in zip(y, noise)]
est = matvec(inv2(H), yn)
print("with noise (0.05, -0.05): estimate =", [round(v, 4) for v in est])

Hbad = [[1.0, 0.95], [0.95, 1.0]]
print("nearly equal paths: det =", round(det2(Hbad), 4))
y2 = matvec(Hbad, xs)
est2 = matvec(inv2(Hbad), [a + b for a, b in zip(y2, noise)])
print("same noise:        estimate =", [round(v, 4) for v in est2])
ni = matvec(inv2(Hbad), noise)
nj = matvec(inv2(H), noise)
print(f"noise size |n| = {math.hypot(*noise):.4f}; after inverse: good H {math.hypot(*nj):.4f},"
      f" bad H {math.hypot(*ni):.4f}")
