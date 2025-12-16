# AJUSTE CUADRÁTICO - MÍNIMOS CUADRADOS (GRADO 2)

import numpy as np
import matplotlib.pyplot as plt

# Datos experimentales
x = np.array([1, 2, 3, 4])
y = np.array([6, 11, 18, 27])

# Ajuste cuadrático
coef = np.polyfit(x, y, 2)
p = np.poly1d(coef)

# Predicción y error
y_pred = p(x)
ECM = np.mean((y - y_pred)**2)

print("Coeficientes del modelo (ax^2 + bx + c):")
print(coef)
print(f"Error cuadrático medio: {ECM:.4f}")

# Gráfica
x_fit = np.linspace(min(x), max(x), 100)

plt.scatter(x, y, label='Datos experimentales')
plt.plot(x_fit, p(x_fit), label='Ajuste cuadrático')
plt.title('Ajuste Polinomial por Mínimos Cuadrados (Grado 2)')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True)
plt.show()
