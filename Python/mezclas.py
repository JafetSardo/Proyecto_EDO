import numpy as np
import matplotlib.pyplot as plt

print("=== MODELO DE MEZCLAS Y DILUCIÓN ===")

# DATOS
re = float(input("Flujo de entrada (L/min): "))
ce = float(input("Concentración de entrada (g/L): "))
rs = float(input("Flujo de salida (L/min): "))
V = float(input("Volumen del tanque (L): "))
Q0 = float(input("Cantidad inicial de sustancia (g): "))
t_final = int(input("Tiempo final: "))

# VECTOR DE TIEMPO
t = np.linspace(0, t_final, 200)

# SOLUCIÓN DEL MODELO
Q = (re * ce * V / rs) + (Q0 - (re * ce * V / rs)) * np.exp(-(rs / V) * t)

# RESULTADO
print("\nCantidad final de sustancia:")
print(round(Q[-1], 2), "g")

# GRÁFICA
plt.plot(t, Q)

plt.xlabel("Tiempo")
plt.ylabel("Cantidad de sustancia (g)")

plt.title("Modelo de Mezclas y Dilución")

plt.grid()

plt.show()