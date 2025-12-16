# MÉTODO DEL TRAPECIO COMPUESTO

import math
import numpy as np

def f(x):
    return x / (x**4 + 1)

# Intervalo y particiones
a, b = 1.0, 3.0
n = 8
h = (b - a) / n

# Nodos y valores
xs = np.array([a + i*h for i in range(n+1)])
fs = np.array([f(x) for x in xs])

# Trapecio compuesto
T = h * (0.5*(fs[0] + fs[-1]) + fs[1:-1].sum())

# Valor de referencia (aproximación muy fina)
xx_ref = np.linspace(a, b, 100000)
ff_ref = np.array([f(x) for x in xx_ref])
ref = np.trapz(ff_ref, xx_ref)

# Estimación numérica de f''(x) para la cota de error
xx = np.linspace(a, b, 1001)
ff = np.array([f(x) for x in xx])
dx = xx[1] - xx[0]

f2 = np.zeros_like(ff)
f2[1:-1] = (ff[2:] - 2*ff[1:-1] + ff[:-2]) / dx**2
f2[0] = (ff[2] - 2*ff[1] + ff[0]) / dx**2
f2[-1] = (ff[-1] - 2*ff[-2] + ff[-3]) / dx**2

M2 = np.max(np.abs(f2))
error_bound = (b - a) / 12.0 * h**2 * M2

# Resultados
print("h =", h)
print("Nodos x_i:", xs)
print("f(x_i):", fs)
print("Trapecio compuesto T =", T)
print("Diferencia (ref - T) =", ref - T)
print("Estimación max |f''| ≈", M2)
print("Cota error trapecio <=", error_bound)
