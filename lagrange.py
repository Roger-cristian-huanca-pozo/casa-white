import numpy as np
import matplotlib.pyplot as plt

# Datos
x_points = np.array([1.0, 2.0, 4.0])
y_points = np.array([2.0, 3.0, 5.0]) 

# Función Lagrange
def lagrange_eval(x, xs, ys):
    n = len(xs)
    total = 0.0
    for i in range(n):
        li = 1.0
        for j in range(n):
            if j != i:
                li *= (x - xs[j]) / (xs[i] - xs[j])
        total += ys[i] * li
    return total

# Punto a evaluar
x_eval = 2.5
y_eval = lagrange_eval(x_eval, x_points, y_points)

print("P(2.5) (Lagrange) =", y_eval)

x_plot = np.linspace(min(x_points)-0.5, max(x_points)+0.5, 100)
y_plot = [lagrange_eval(x, x_points, y_points) for x in x_plot]

plt.figure()
plt.plot(x_plot, y_plot, label="Polinomio de Lagrange")
plt.scatter(x_points, y_points, marker='o', label="Puntos dados")
plt.scatter(x_eval, y_eval, marker='x', label="Punto evaluado")

plt.xlabel("x")
plt.ylabel("y")
plt.title("Interpolación de Lagrange")
plt.legend()
plt.grid(True)
plt.show()
