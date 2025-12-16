import math
import pandas as pd

# Método de Taylor de orden 2
def taylor2_method(f, f2, x0, y0, h, steps):
    xs = [x0]
    ys = [y0]

    x = x0
    y = y0

    for _ in range(steps):
        y = y + h*f(x, y) + (h**2 / 2)*f2(x, y)
        x = x + h
        xs.append(x)
        ys.append(y)

    return xs, ys

# Definición del problema
f = lambda x, y: math.sin(x) + y
f2 = lambda x, y: math.cos(x) + math.sin(x) + y

x0, y0 = 0.0, 0.0
h = 0.2
steps = 2

# Taylor orden 2
xs, ys = taylor2_method(f, f2, x0, y0, h, steps)

# Tabla de resultados
df = pd.DataFrame({
    'x': xs,
    'y_taylor2': ys
})

print(df)
