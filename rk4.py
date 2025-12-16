import math

# EDO: y' = -2y
def f(t, y):
    return -2 * y

# Condiciones iniciales
t0 = 0.0
y0 = 1.0
h = 0.1

# Método de Runge-Kutta de 4to orden
k1 = f(t0, y0)
k2 = f(t0 + h/2, y0 + (h/2) * k1)
k3 = f(t0 + h/2, y0 + (h/2) * k2)
k4 = f(t0 + h, y0 + h * k3)

y_rk4 = y0 + (h/6) * (k1 + 2*k2 + 2*k3 + k4)

print(f"RK4: y(0.1) = {y_rk4:.6f}")
