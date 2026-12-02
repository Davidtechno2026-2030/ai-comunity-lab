# MODULO 04 - LECCION 06
# Simulacion didactica de aprendizaje no supervisado y por refuerzo

print("1. APRENDIZAJE NO SUPERVISADO")
print("-----------------------------")

datos = [10, 12, 11, 30, 32, 31]

grupo_bajo = []
grupo_alto = []

for valor in datos:
    if valor < 20:
        grupo_bajo.append(valor)
    else:
        grupo_alto.append(valor)

print("Datos originales:", datos)
print("Grupo de valores bajos:", grupo_bajo)
print("Grupo de valores altos:", grupo_alto)

print("\n2. APRENDIZAJE POR REFUERZO")
print("---------------------------")

acciones = {
    "avanzar": 10,
    "esperar": 2,
    "retroceder": -5
}

for accion, recompensa in acciones.items():
    print(accion, "-> recompensa:", recompensa)

mejor_accion = max(acciones, key=acciones.get)

print("\nAccion con mayor recompensa:", mejor_accion)
print("\nNota: es una simulacion con reglas fijas, no un agente entrenado.")
