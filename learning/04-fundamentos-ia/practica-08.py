# MODULO 04 - LECCION 08
# Simulacion de una neurona artificial

def neurona(entradas, pesos, sesgo):
    suma = 0

    for entrada, peso in zip(entradas, pesos):
        suma += entrada * peso

    suma += sesgo

    salida = 1 if suma >= 0 else 0

    return suma, salida


entradas = [1, 0, 1]
pesos = [0.5, -0.3, 0.8]
sesgo = -0.4

suma, salida = neurona(entradas, pesos, sesgo)

print("ENTRADAS:", entradas)
print("PESOS:", pesos)
print("SESGO:", sesgo)
print("SUMA PONDERADA:", suma)
print("SALIDA DE LA NEURONA:", salida)

print("\nNota: los pesos son fijos; esta neurona no ha sido entrenada.")
