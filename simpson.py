# MÉTODO DE SIMPSON 1/3 COMPUESTO

import math
import numpy as np

# Función a integrar
def f(x):
    return x**3 / (1.0 + math.sqrt(x))

# Intervalo y número de subintervalos (n debe ser par)
a, b = 2.0, 5.0
n = 6

# Simpson 1/3 compuesto
def simpson_1_3_compuesto(f, a, b, n):
    if n % 2 == 1:
        raise ValueError("n debe ser par para Simpson 1/3")

    h = (b - a) / n
    xs = [a + i*h for i in range(n+1)]
    ys = [f(x) for x in xs]

    S = ys[0] + ys[-1] \
        + 4*sum(ys[i] for i in range(1, n, 2)) \
        + 2*sum(ys[i] for i in range(2, n-1, 2))

    return (h / 3) * S

# Cálculo con n = 6
S = simpson_1_3_compuesto(f, a, b, n)

# Resultados
h = (b - a) / n
xs = np.array([a + i*h for i in range(n+1)])
fs = np.array([f(x) for x in xs])

print("h =", h)
print("x_i:", xs)
print("f(x_i):", fs)
print("Simpson 1/3 compuesto S =", S)
