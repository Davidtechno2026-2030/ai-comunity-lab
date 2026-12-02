# MODULO 04 - LECCION 07
# Simulacion de division de un dataset

datos = [
    10, 12, 14, 16, 18,
    20, 22, 24, 26, 28
]

entrenamiento = datos[:6]
validacion = datos[6:8]
prueba = datos[8:]

print("DATASET ORIGINAL")
print(datos)

print("\nENTRENAMIENTO")
print(entrenamiento)

print("\nVALIDACION")
print(validacion)

print("\nPRUEBA")
print(prueba)

print("\nRESUMEN")
print("Total:", len(datos))
print("Entrenamiento:", len(entrenamiento))
print("Validacion:", len(validacion))
print("Prueba:", len(prueba))

print("\nINFERENCIA SIMULADA")
nuevo_dato = 30
prediccion = "valor alto" if nuevo_dato >= 20 else "valor bajo"
print("Dato:", nuevo_dato)
print("Prediccion:", prediccion)

print("\nNota: division e inferencia simuladas; no se entrena un modelo.")
