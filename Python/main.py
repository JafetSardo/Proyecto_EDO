import numpy as np
import matplotlib.pyplot as plt

# -----------------------------------
# LEY DE ENFRIAMIENTO DE NEWTON
# -----------------------------------

def enfriamiento():

    print("\n=== LEY DE ENFRIAMIENTO DE NEWTON ===")

    Tm = float(input("Temperatura ambiente (°C): "))
    T0 = float(input("Temperatura inicial (°C): "))
    k = float(input("Constante k: "))
    t_final = int(input("Tiempo final: "))

    t = np.linspace(0, t_final, 300)

    T = Tm + (T0 - Tm) * np.exp(-k * t)

    print("\nTemperatura final:")
    print(round(T[-1], 2), "°C")

    plt.figure(figsize=(8,5))

    plt.plot(t, T, linewidth=3)

    plt.xlabel("Tiempo")
    plt.ylabel("Temperatura")
    plt.title("Ley de Enfriamiento de Newton")

    plt.grid()

    plt.show()


# -----------------------------------
# CRECIMIENTO EXPONENCIAL
# -----------------------------------

def crecimiento():

    print("\n=== CRECIMIENTO Y DECAIMIENTO ===")

    P0 = float(input("Cantidad inicial: "))
    k = float(input("Constante k: "))
    t_final = int(input("Tiempo final: "))

    t = np.linspace(0, t_final, 300)

    P = P0 * np.exp(k * t)

    print("\nCantidad final:")
    print(round(P[-1], 2))

    plt.figure(figsize=(8,5))

    plt.plot(t, P, linewidth=3)

    plt.xlabel("Tiempo")
    plt.ylabel("Cantidad")
    plt.title("Crecimiento y Decaimiento Exponencial")

    plt.grid()

    plt.show()


# -----------------------------------
# MEZCLAS Y DILUCIÓN
# -----------------------------------

def mezclas():

    print("\n=== MEZCLAS Y DILUCIÓN ===")

    re = float(input("Flujo entrada (L/min): "))
    ce = float(input("Concentración entrada (g/L): "))
    rs = float(input("Flujo salida (L/min): "))
    V = float(input("Volumen tanque (L): "))
    Q0 = float(input("Cantidad inicial (g): "))
    t_final = int(input("Tiempo final: "))

    t = np.linspace(0, t_final, 300)

    Q = (re * ce * V / rs) + \
        (Q0 - (re * ce * V / rs)) * np.exp(-(rs / V) * t)

    print("\nCantidad final:")
    print(round(Q[-1], 2), "g")

    plt.figure(figsize=(8,5))

    plt.plot(t, Q, linewidth=3)

    plt.xlabel("Tiempo")
    plt.ylabel("Cantidad de sustancia")
    plt.title("Modelo de Mezclas y Dilución")

    plt.grid()

    plt.show()


# -----------------------------------
# MENÚ PRINCIPAL
# -----------------------------------

while True:

    print("\n==============================")
    print(" MODELADO DE FENÓMENOS")
    print("==============================")

    print("1. Ley de Enfriamiento")
    print("2. Crecimiento Exponencial")
    print("3. Mezclas y Dilución")
    print("4. Salir")

    opcion = input("\nSeleccione una opción: ")

    if opcion == "1":
        enfriamiento()

    elif opcion == "2":
        crecimiento()

    elif opcion == "3":
        mezclas()

    elif opcion == "4":
        print("\nSimulacion Finalizada Correctamente")
        break

    else:
        print("\nOpción inválida")