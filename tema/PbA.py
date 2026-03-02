import numpy as np

np.random.seed(0)
A = np.random.randint(1, 11, (4, 3))
B = np.random.randint(1, 11, (3, 5))
C = A @ B

suma = np.sum(C)
media_col = np.mean(C, axis=0)
max_val = np.max(C)

M = np.random.randint(1, 11, (3, 3))
inv_M = np.linalg.inv(M)
det_M = np.linalg.det(M)
identity_check = np.allclose(M @ inv_M, np.eye(3))

print("Matricea A:\n", A)
print("Matricea B:\n", B)
print("Produs C = A @ B:\n", C)
print("Suma elementelor din C:", suma)
print("Media pe coloane ale lui C:", media_col)
print("Valoarea maximă din C:", max_val)
print("\nMatricea M:\n", M)
print("Inversa lui M:\n", inv_M)
print("Determinantul lui M:", det_M)
print("M @ M_inv este aproape de matricea identitate:", identity_check)