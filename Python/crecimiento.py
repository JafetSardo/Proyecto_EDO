import numpy as np
import matplotlib.pyplot as plt

print("=== CRECIMIENTO Y DECAIMIENTO EXPONENCIAL ===")

# DATOS
P0 = float(input("Población inicial: "))
k = float(input("Constante de crecimiento/decaimiento k: "))
t_final = int(input("Tiempo final: "))

# VECTOR TIEMPO
t = np.linspace(0, t_final, 200)

# ECUACIÓN
P = P0 * np.exp(k * t)

# RESULTADO
print("\nCantidad final:")
print(round(P[-1], 2))

# GRÁFICA
plt.plot(t, P)

plt.xlabel("Tiempo")
plt.ylabel("Población")

plt.title("Crecimiento y Decaimiento Exponencial")

plt.grid()

plt.show()