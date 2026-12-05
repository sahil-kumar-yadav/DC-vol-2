"""Chapter 15 lab: eigenvalues, diagonalisation and MIMO singular values.

Run:  python3 ch15_eigen.py
Standard library only.
"""
import cmath
import math


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))]
            for i in range(len(A))]


def matvec(A, x):
    return [sum(a * b for a, b in zip(row, x)) for row in A]


def transpose(A):
    return [list(r) for r in zip(*A)]


def eig2(A):
    """Eigenvalues of a 2x2 matrix from  lam^2 - tr lam + det = 0."""
    tr = A[0][0] + A[1][1]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    d = cmath.sqrt(tr * tr - 4 * det)
    return (tr + d) / 2, (tr - d) / 2, tr, det


def eigvec2(A, lam):
    """A vector v with A v = lam v (first nonzero row of A - lam I)."""
    a, b = A[0][0] - lam, A[0][1]
    c, d = A[1][0], A[1][1] - lam
    if abs(a) + abs(b) > 1e-12:
        v = [-b, a]
    else:
        v = [-d, c]
    n = math.hypot(*v)
    v = [t / n for t in v]
    if v[0] < -1e-12 or (abs(v[0]) < 1e-12 and v[1] < 0):
        v = [-t for t in v]            # sign convention: first entry positive
    return v


def clean(M):
    return [[round(v, 9) + 0.0 for v in r] for r in M]


# ---- 1. A symmetric matrix ---------------------------------------------
A = [[2.0, 1.0], [1.0, 2.0]]
l1, l2, tr, det = eig2(A)
print(f"A = [[2,1],[1,2]]: trace {tr:g}, det {det:g}; eigenvalues {l1.real:g}, {l2.real:g}")
for lam in (l1.real, l2.real):
    v = eigvec2(A, lam)
    Av = matvec(A, v)
    print(f"  lambda = {lam:g}: v = ({v[0]:.4f}, {v[1]:.4f}); A v = ({Av[0]:.4f}, {Av[1]:.4f});"
          f" lambda v = ({lam * v[0]:.4f}, {lam * v[1]:.4f})")
v1, v2 = eigvec2(A, 3.0), eigvec2(A, 1.0)
print(f"  v1 . v2 = {v1[0] * v2[0] + v1[1] * v2[1]:.1e} (orthogonal)")
print(f"  sum of eigenvalues = trace: {l1.real + l2.real:g}; product = det: {l1.real * l2.real:g}")

# ---- 2. Diagonalisation and powers -------------------------------------
V = [[v1[0], v2[0]], [v1[1], v2[1]]]
Lam = [[3.0, 0.0], [0.0, 1.0]]
rec = matmul(matmul(V, Lam), transpose(V))
print("V Lambda V^T =", clean(rec))
P = [[1.0, 0.0], [0.0, 1.0]]
for _ in range(10):
    P = matmul(P, A)
Lam10 = [[3.0 ** 10, 0.0], [0.0, 1.0]]
P2 = matmul(matmul(V, Lam10), transpose(V))
print("A^10 by multiplying:", clean(P))
print("A^10 by V Lambda^10 V^T:", clean(P2))
print("(3^10 + 1)/2 =", (3 ** 10 + 1) // 2, " (3^10 - 1)/2 =", (3 ** 10 - 1) // 2)

# ---- 3. A non-symmetric example ----------------------------------------
B = [[4.0, 1.0], [2.0, 3.0]]
b1, b2, tr, det = eig2(B)
print(f"B = [[4,1],[2,3]]: eigenvalues {b1.real:g}, {b2.real:g} (trace {tr:g}, det {det:g})")
for lam, v in ((5.0, [1.0, 1.0]), (2.0, [1.0, -2.0])):
    print(f"  B ({v[0]:g},{v[1]:g}) = {matvec(B, v)}  = {lam:g} x ({v[0]:g},{v[1]:g})")

# ---- 4. Rotation: complex eigenvalues ----------------------------------
th = math.radians(30)
Rm = [[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]]
r1, r2, tr, det = eig2(Rm)
print(f"rotation by 30 deg: eigenvalues {r1.real:.4f}{r1.imag:+.4f}j and {r2.real:.4f}{r2.imag:+.4f}j;"
      f" |lambda| = {abs(r1):.4f}; angle {math.degrees(cmath.phase(r1)):.1f} deg")

# ---- 5. MIMO channel: singular values ----------------------------------
H = [[1.0, 0.5], [0.4, 1.0]]
G = matmul(transpose(H), H)
g1, g2, tr, det = eig2(G)
s1, s2 = math.sqrt(g1.real), math.sqrt(g2.real)
print(f"H^T H = {clean(G)}; eigenvalues {g1.real:.4f}, {g2.real:.4f}")
print(f"singular values {s1:.4f}, {s2:.4f}; product {s1 * s2:.4f} = |det H| = {abs(1.0 - 0.2):.4f}")
vv = [eigvec2(G, g1.real), eigvec2(G, g2.real)]
for s, v in zip((s1, s2), vv):
    Hv = matvec(H, v)
    u = [t / s for t in Hv]
    print(f"  H v = ({Hv[0]:.4f}, {Hv[1]:.4f}); sigma u = ({s * u[0]:.4f}, {s * u[1]:.4f}); |u| = {math.hypot(*u):.4f}")
uu = [[t / s for t in matvec(H, v)] for s, v in zip((s1, s2), vv)]
print(f"  u1 . u2 = {uu[0][0] * uu[1][0] + uu[0][1] * uu[1][1]:.1e}")

# ---- 6. Parallel channels and a preview of capacity --------------------
rho = 10.0
Hbad = [[1.0, 0.95], [0.95, 1.0]]
Gb = matmul(transpose(Hbad), Hbad)
b1_, b2_, _, _ = eig2(Gb)
sb1, sb2 = math.sqrt(b1_.real), math.sqrt(b2_.real)
print(f"nearly equal paths: singular values {sb1:.4f}, {sb2:.4f}; ratio {sb1 / sb2:.1f}")
for name, a, b in (("H", s1, s2), ("H bad", sb1, sb2)):
    bits = math.log2(1 + rho / 2 * a * a) + math.log2(1 + rho / 2 * b * b)
    print(f"  {name:6s}: sum log2(1 + (rho/2) sigma^2) = {math.log2(1 + rho / 2 * a * a):.3f} + "
          f"{math.log2(1 + rho / 2 * b * b):.3f} = {bits:.3f} bit per use (rho = 10)")

# ---- 7. Two coupled tanks: x' = A x with A = [[-2, 1], [1, -2]] -----------
Ac = [[-2.0, 1.0], [1.0, -2.0]]
c1, c2, tr, det = eig2(Ac)
print(f"coupled tanks: eigenvalues {c1.real:g}, {c2.real:g}; "
      f"A(1,1) = {matvec(Ac, [1, 1])}, A(1,-1) = {matvec(Ac, [1, -1])}")
t1 = 1.0
xa = 0.5 * (math.exp(-t1) + math.exp(-3 * t1))
xb = 0.5 * (math.exp(-t1) - math.exp(-3 * t1))
x, h = [1.0, 0.0], 1e-5
for _ in range(int(t1 / h)):
    d = matvec(Ac, x)
    x = [x[0] + h * d[0], x[1] + h * d[1]]
print(f"x(1) from modes: ({xa:.4f}, {xb:.4f}); from small steps: ({x[0]:.4f}, {x[1]:.4f})")

# ---- 8. Directions for the SVD figure -------------------------------------
for s, v in zip((s1, s2), vv):
    u = [t / s for t in matvec(H, v)]
    print(f"sigma = {s:.4f}: v at {math.degrees(math.atan2(v[1], v[0])):.1f} deg,"
          f" u at {math.degrees(math.atan2(u[1], u[0])):.1f} deg")
