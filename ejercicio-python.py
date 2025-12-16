import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

x = np.array([2, 6, 8, 8, 12, 16, 20, 20, 22, 26])
y = np.array([58, 105, 88, 118, 117, 137, 157, 169, 149, 202])

n = len(x)

print("="*60)
print("REGRESIÓN LINEAL - PREDICCIÓN DE VENTAS")
print("="*60)
print(f"\nNúmero de observaciones: {n}")

sum_x = np.sum(x)
sum_y = np.sum(y)
sum_xy = np.sum(x * y)
sum_x2 = np.sum(x ** 2)
sum_y2 = np.sum(y ** 2)

print(f"\nΣx = {sum_x}")
print(f"Σy = {sum_y}")
print(f"Σxy = {sum_xy}")
print(f"Σx² = {sum_x2}")
print(f"Σy² = {sum_y2}")

theta_1 = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x ** 2)

theta_0 = (sum_y - theta_1 * sum_x) / n

print("\n" + "="*60)
print("ECUACIÓN DE REGRESIÓN LINEAL")
print("="*60)
print(f"\nŷ = θ₀ + θ₁·x")
print(f"ŷ = {theta_0:.4f} + {theta_1:.4f}·x")
print(f"\nInterpretación:")
print(f"  - θ₀ (intercepto) = {theta_0:.4f}")
print(f"  - θ₁ (pendiente) = {theta_1:.4f}")
print(f"  Por cada 1000 habitantes adicionales,")
print(f"  las ventas aumentan en ${theta_1:.4f} mil pesos")

y_pred = theta_0 + theta_1 * x

print("\n" + "="*60)
print("PREDICCIONES PARA NUEVAS SUCURSALES")
print("="*60)

x_pred1 = 14
y_pred1 = theta_0 + theta_1 * x_pred1
print(f"\nCiudad 1: 14,000 habitantes (x = 14)")
print(f"Ventas estimadas: ${y_pred1:.2f} mil pesos")
print(f"Equivalente a: ${y_pred1 * 1000:.2f} pesos")

x_pred2 = 30
y_pred2 = theta_0 + theta_1 * x_pred2
print(f"\nCiudad 2: 30,000 habitantes (x = 30)")
print(f"Ventas estimadas: ${y_pred2:.2f} mil pesos")
print(f"Equivalente a: ${y_pred2 * 1000:.2f} pesos")
print("\n" + "="*60)
print("MÉTRICAS DE ERROR")
print("="*60)

# 1. Error Absoluto Medio (MAE)
mae = (1/n) * np.sum(np.abs(y - y_pred))
print(f"\n1. MAE (Error Absoluto Medio):")
print(f"   MAE = (1/n) × Σ|yᵢ - ŷᵢ|")
print(f"   MAE = {mae:.4f} mil pesos")

# 2. Error Cuadrático Medio (MSE)
mse = (1/n) * np.sum((y - y_pred) ** 2)
print(f"\n2. MSE (Error Cuadrático Medio):")
print(f"   MSE = (1/n) × Σ(yᵢ - ŷᵢ)²")
print(f"   MSE = {mse:.4f}")

# 3. Raíz del Error Cuadrático Medio (RMSE)
rmse = np.sqrt(mse)
print(f"\n3. RMSE (Raíz del Error Cuadrático Medio):")
print(f"   RMSE = √MSE")
print(f"   RMSE = {rmse:.4f} mil pesos")

# 4. Error Porcentual Absoluto Medio (MAPE)
mape = (1/n) * np.sum(np.abs((y - y_pred) / y)) * 100
print(f"\n4. MAPE (Error Porcentual Absoluto Medio):")
print(f"   MAPE = (1/n) × Σ|(yᵢ - ŷᵢ)/yᵢ| × 100")
print(f"   MAPE = {mape:.4f}%")

ss_res = np.sum((y - y_pred) ** 2)
ss_tot = np.sum((y - np.mean(y)) ** 2)  
r_squared = 1 - (ss_res / ss_tot)

print(f"\n5. R² (Coeficiente de Determinación):")
print(f"   R² = {r_squared:.4f}")
print(f"   El modelo explica el {r_squared*100:.2f}% de la variabilidad")

print("\n" + "="*60)
print("TABLA DE DATOS Y PREDICCIONES")
print("="*60)

df = pd.DataFrame({
    'Sucursal': range(1, n+1),
    'Población (x)': x,
    'Ventas Real (y)': y,
    'Ventas Pred (ŷ)': np.round(y_pred, 2),
    'Error (y-ŷ)': np.round(y - y_pred, 2),
    'Error²': np.round((y - y_pred)**2, 2),
    '|Error|': np.round(np.abs(y - y_pred), 2),
    '|Error%|': np.round(np.abs((y - y_pred) / y) * 100, 2)
})

print("\n", df.to_string(index=False))


fig, axes = plt.subplots(2, 2, figsize=(15, 12))
fig.suptitle('ANÁLISIS DE REGRESIÓN LINEAL - PREDICCIÓN DE VENTAS', 
             fontsize=16, fontweight='bold')

# Gráfico 1: Diagrama de dispersión con línea de regresión
ax1 = axes[0, 0]
ax1.scatter(x, y, color='blue', s=100, alpha=0.6, label='Datos reales', 
            edgecolors='black', linewidth=1.5)
x_line = np.linspace(x.min()-2, 32, 100)
y_line = theta_0 + theta_1 * x_line
ax1.plot(x_line, y_line, color='red', linewidth=2, label='Línea de regresión')

# Agregar predicciones
ax1.scatter([x_pred1, x_pred2], [y_pred1, y_pred2], 
           color='green', s=150, marker='*', 
           label='Predicciones', edgecolors='black', linewidth=1.5, zorder=5)

ax1.set_xlabel('Población (miles de habitantes)', fontsize=11, fontweight='bold')
ax1.set_ylabel('Ventas (miles de pesos)', fontsize=11, fontweight='bold')
ax1.set_title('Regresión Lineal: Población vs Ventas', fontsize=12, fontweight='bold')
ax1.legend(loc='upper left')
ax1.grid(True, alpha=0.3)
ax1.text(0.05, 0.95, f'ŷ = {theta_0:.2f} + {theta_1:.2f}x\nR² = {r_squared:.4f}',
         transform=ax1.transAxes, fontsize=10, verticalalignment='top',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

# Gráfico 2: Residuos
ax2 = axes[0, 1]
residuos = y - y_pred
ax2.scatter(y_pred, residuos, color='purple', s=100, alpha=0.6, 
           edgecolors='black', linewidth=1.5)
ax2.axhline(y=0, color='red', linestyle='--', linewidth=2)
ax2.set_xlabel('Valores Predichos (ŷ)', fontsize=11, fontweight='bold')
ax2.set_ylabel('Residuos (y - ŷ)', fontsize=11, fontweight='bold')
ax2.set_title('Gráfico de Residuos', fontsize=12, fontweight='bold')
ax2.grid(True, alpha=0.3)

# Gráfico 3: Comparación de valores reales vs predichos
ax3 = axes[1, 0]
x_pos = np.arange(1, n+1)
width = 0.35
ax3.bar(x_pos - width/2, y, width, label='Ventas Reales', 
        color='skyblue', edgecolor='black', linewidth=1.2)
ax3.bar(x_pos + width/2, y_pred, width, label='Ventas Predichas', 
        color='lightcoral', edgecolor='black', linewidth=1.2)
ax3.set_xlabel('Sucursal', fontsize=11, fontweight='bold')
ax3.set_ylabel('Ventas (miles de pesos)', fontsize=11, fontweight='bold')
ax3.set_title('Comparación: Ventas Reales vs Predichas', fontsize=12, fontweight='bold')
ax3.set_xticks(x_pos)
ax3.legend()
ax3.grid(True, alpha=0.3, axis='y')

# Gráfico 4: Métricas de error
ax4 = axes[1, 1]
metricas = ['MAE', 'MSE', 'RMSE', 'MAPE']
valores = [mae, mse, rmse, mape]
colores = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A']

bars = ax4.barh(metricas, valores, color=colores, edgecolor='black', linewidth=1.5)
ax4.set_xlabel('Valor', fontsize=11, fontweight='bold')
ax4.set_title('Métricas de Error del Modelo', fontsize=12, fontweight='bold')
ax4.grid(True, alpha=0.3, axis='x')

# Agregar valores en las barras
for i, (bar, valor) in enumerate(zip(bars, valores)):
    if i == 3:  # MAPE
        ax4.text(valor + 0.5, bar.get_y() + bar.get_height()/2, 
                f'{valor:.2f}%', va='center', fontweight='bold')
    else:
        ax4.text(valor + 1, bar.get_y() + bar.get_height()/2, 
                f'{valor:.2f}', va='center', fontweight='bold')

plt.tight_layout()
plt.show()

print("\n" + "="*60)
print("CONCLUSIONES")
print("="*60)

print(f"""
1. RELACIÓN ENTRE VARIABLES
   Al aplicar el modelo de regresión lineal, se obtuvo la ecuación:
   ŷ = {theta_0:.4f} + {theta_1:.4f}x
   
   Esto significa que por cada mil habitantes adicionales en una ciudad, las ventas
   trimestrales aumentan aproximadamente en ${theta_1:.2f} mil pesos. Se confirma
   que existe una relación directamente proporcional entre la población y las ventas,
   lo cual tiene sentido desde el punto de vista del negocio.

2. ANÁLISIS DE ERRORES
   Las métricas de error calculadas muestran:
   - MAE = {mae:.2f} mil pesos: En promedio, las predicciones se desvían {mae:.2f}
     mil pesos del valor real.
   - RMSE = {rmse:.2f} mil pesos: La desviación típica de los errores es de 
     {rmse:.2f} mil pesos, penalizando más los errores grandes.
   - MAPE = {mape:.2f}%: El error porcentual promedio es de {mape:.2f}%, lo cual
     representa un nivel {"bajo de error" if mape < 10 else "aceptable de error" if mape < 15 else "moderado de error"}.
   
   Estos valores indican que el modelo tiene {"una buena capacidad predictiva" if mape < 12 else "una capacidad predictiva aceptable"}, 
   aunque siempre existirá cierto nivel de incertidumbre inherente a cualquier 
   predicción.

3. PREDICCIONES PARA NUEVAS SUCURSALES
   Aplicando el modelo obtenido:
   
   • Ciudad con 14,000 habitantes: Se estima una venta trimestral de 
     ${y_pred1:.2f} mil pesos (${y_pred1*1000:,.2f} pesos).
   
   • Ciudad con 30,000 habitantes: Se estima una venta trimestral de 
     ${y_pred2:.2f} mil pesos (${y_pred2*1000:,.2f} pesos).
   
   Es importante mencionar que la segunda predicción (30,000 hab.) se encuentra
   ligeramente fuera del rango de datos originales (2,000-26,000 hab.), por lo
   que debe tomarse con mayor precaución. Realizar una extrapolación muy lejana
   puede resultar en estimaciones menos confiables.

   
""")

print("="*60)
print("FIN DEL ANÁLISIS")
print("="*60)