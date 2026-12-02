# MODULO 04 - LECCION 10
# Pruebas del clasificador KNN del proyecto

import runpy

ruta = "learning/04-fundamentos-ia/proyecto-ia/clasificador.py"

proyecto = runpy.run_path(ruta)
clasificar = proyecto["clasificar"]

pruebas = [
    {"nombre": "Prueba ligera", "peso": 11, "color": 1},
    {"nombre": "Prueba pesada", "peso": 31, "color": 2},
    {"nombre": "Elemento intermedio", "peso": 20, "color": 1}
]

print("\nPRUEBAS DEL CLASIFICADOR KNN")
print("----------------------------")

for elemento in pruebas:
    resultado = clasificar(elemento)

    print(
        elemento["nombre"],
        "->",
        resultado
    )

print("\nPROYECTO FINALIZADO")
print("Se han probado tres elementos.")
print("El clasificador utiliza los vecinos mas cercanos.")
print("Es un ejemplo educativo, no un modelo de produccion.")
