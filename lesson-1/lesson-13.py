import numpy as np

# 1. 10 dan 49 gacha vector
v1 = np.arange(10, 50)
print("1)", v1)

# 2. 0 dan 8 gacha 3x3 matrix
m1 = np.arange(9).reshape(3, 3)
print("\n2)\n", m1)

# 3. 3x3 identity matrix
identity = np.eye(3)
print("\n3)\n", identity)

# 4. 3x3x3 random array
arr3d = np.random.random((3, 3, 3))
print("\n4)\n", arr3d)

# 5. 10x10 random array + min & max
m2 = np.random.random((10, 10))
print("\n5) Min:", m2.min(), "Max:", m2.max())

# 6. 30 o'lchamli random vector + mean
v2 = np.random.random(30)
print("\n6) Mean:", v2.mean())

# 7. 5x5 random matrix normalization
m3 = np.random.random((5, 5))
normalized = (m3 - m3.min()) / (m3.max() - m3.min())
print("\n7) Normalized Matrix:\n", normalized)

# 8. 5x3 * 3x2 matrix product
A = np.random.random((5, 3))
B = np.random.random((3, 2))
product1 = np.dot(A, B)
print("\n8) Matrix Product (5x3 * 3x2):\n", product1)

# 9. Ikki 3x3 matrix dot product
C = np.random.random((3, 3))
D = np.random.random((3, 3))
dot_product = np.dot(C, D)
print("\n9) Dot Product:\n", dot_product)

# 10. 4x4 matrix transpose
m4 = np.random.random((4, 4))
print("\n10) Transpose:\n", m4.T)

# 11. 3x3 matrix determinant
m5 = np.random.random((3, 3))
det = np.linalg.det(m5)
print("\n11) Determinant:", det)

# 12. A (3x4) va B (4x3) matrix product
A2 = np.random.random((3, 4))
B2 = np.random.random((4, 3))
product2 = np.dot(A2, B2)
print("\n12) A·B:\n", product2)

# 13. 3x3 matrix * 3x1 vector
m6 = np.random.random((3, 3))
v3 = np.random.random((3, 1))
mv_product = np.dot(m6, v3)
print("\n13) Matrix-Vector Product:\n", mv_product)

# 14. Linear system Ax = b yechish
A3 = np.random.random((3, 3))
b = np.random.random((3, 1))
x = np.linalg.solve(A3, b)
print("\n14) Yechim x:\n", x)

# 15. 5x5 matrix row-wise va column-wise sum
m7 = np.random.random((5, 5))
row_sum = m7.sum(axis=1)
col_sum = m7.sum(axis=0)
print("\n15) Row sums:", row_sum)
print("Column sums:", col_sum)
