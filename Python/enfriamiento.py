import numpy as np
import matplotlib.pyplot as plt

print("=== LEY DE ENFRIAMIENTO DE NEWTON ===")

# DATOS
Tm = float(input("Temperatura ambiente (°C): "))
T0 = float(input("Temperatura inicial del objeto (°C): "))
k = float(input("Constante de enfriamiento k: "))
t_final = int(input("Tiempo final: "))

# VECTOR DE TIEMPO
t = np.linspace(0, t_final, 200)

# ECUACIÓN
T = Tm + (T0 - Tm) * np.exp(-k * t)

# RESULTADO FINAL
print("\nTemperatura después de", t_final, "unidades de tiempo:")
print(round(T[-1], 2), "°C")

# GRÁFICA
plt.plot(t, T)

plt.xlabel("Tiempo")
plt.ylabel("Temperatura")
plt.title("Ley de Enfriamiento de Newton")

plt.grid()

plt.show()