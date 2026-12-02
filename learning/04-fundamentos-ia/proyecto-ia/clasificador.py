# Clasificador educativo basado en vecinos cercanos
# Ejemplo didáctico con datos ficticios.

from math import sqrt

datos = [
    {"nombre": "Elemento A", "peso": 10, "color": 1, "clase": "ligero"},
    {"nombre": "Elemento B", "peso": 12, "color": 1, "clase": "ligero"},
    {"nombre": "Elemento C", "peso": 30, "color": 2, "clase": "pesado"},
    {"nombre": "Elemento D", "peso": 32, "color": 2, "clase": "pesado"},
]

def distancia(elemento, ejemplo):
    diferencia_peso = elemento["peso"] - ejemplo["peso"]
    diferencia_color = elemento["color"] - ejemplo["color"]
    return sqrt(diferencia_peso ** 2 + diferencia_color ** 2)

def clasificar(elemento, vecinos=3):
    comparaciones = []

    for ejemplo in datos:
        comparaciones.append(
            (distancia(elemento, ejemplo), ejemplo["clase"])
        )

    comparaciones.sort(key=lambda item: item[0])
    seleccionados = comparaciones[:vecinos]

    votos = {}
    for _, clase in seleccionados:
        votos[clase] = votos.get(clase, 0) + 1

    return max(votos, key=votos.get)

nuevo = {"peso": 11, "color": 1}

print("CLASIFICADOR EDUCATIVO")
print("======================")
print("Datos nuevos:", nuevo)
print("Categoría predicha:", clasificar(nuevo))
print()
print("Nota: demostración sencilla con datos ficticios.")
