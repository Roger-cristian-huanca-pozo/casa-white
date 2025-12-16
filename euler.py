import math
import pandas as pd

# Método de Euler
def euler_method(f, x0, y0, h, steps):
    xs = [x0]
    ys = [y0]

    x = x0
    y = y0

    for _ in range(steps):
        y = y + h * f(x, y)
        x = x + h
        xs.append(x)
        ys.append(y)

    return xs, ys

# Definición del problema
f = lambda x, y: -2*y + x
x0, y0 = 0.0, 0.0
h = 0.1
steps = 3

# Euler
xs, ys = euler_method(f, x0, y0, h, steps)

# Solución exacta
exact = [x/2 - 0.25 + 0.25 * math.exp(-2*x) for x in xs]

# Tabla de resultados
df = pd.DataFrame({
    'x': xs,
    'y_euler': ys,
    'y_exact': exact
})
df['error'] = df['y_exact'] - df['y_euler']

print(df)
