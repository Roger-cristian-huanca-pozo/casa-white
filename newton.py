import numpy as np
import matplotlib.pyplot as plt

# -----------------------------------------------
# Diferencias divididas de Newton
# -----------------------------------------------
def divided_differences(xs, ys):
    n = len(xs)
    table = np.zeros((n, n))
    table[:, 0] = ys

    for j in range(1, n):
        for i in range(n - j):
            table[i, j] = (table[i+1, j-1] - table[i, j-1]) / (xs[i+j] - xs[i])

    coef = table[0, :]
    return coef, table


# -----------------------------------------------
# Evaluación del polinomio de Newton
# -----------------------------------------------
def newton_eval(coef, xs, x):
    n = len(coef)
    result = coef[n-1]
    for k in range(n-2, -1, -1):
        result = result * (x - xs[k]) + coef[k]
    return result


# -----------------------------------------------
# Datos
# -----------------------------------------------
xs = np.array([1.0, 2.0, 3.0, 4.0])
ys = np.array([1.0, 4.0, 9.0, 16.0]) #math.e**x for x in x_points

coef, table = divided_differences(xs, ys)

# -----------------------------------------------
# Evaluación puntual
# -----------------------------------------------
x_eval = 2.5
y_eval = newton_eval(coef, xs, x_eval)

print("Coeficientes:", coef)
print("P(2.5) =", y_eval)

# -----------------------------------------------
# GRÁFICA
# -----------------------------------------------
x_plot = np.linspace(min(xs) - 0.5, max(xs) + 0.5, 200)
y_plot = [newton_eval(coef, xs, x) for x in x_plot]

plt.figure()
plt.plot(x_plot, y_plot, label="Polinomio de Newton")
plt.scatter(xs, ys, marker='o', label="Puntos dados")
plt.scatter(x_eval, y_eval, marker='x', label="Punto evaluado")

plt.xlabel("x")
plt.ylabel("y")
plt.title("Interpolación de Newton (Diferencias Divididas)")
plt.legend()
plt.grid(True)
plt.show()
