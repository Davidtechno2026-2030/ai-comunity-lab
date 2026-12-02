# MODULO 05 - PRACTICA 02
# Primer modelo real de Machine Learning
# K-Nearest Neighbors para regresion

from sklearn.neighbors import KNeighborsRegressor

# Caracteristicas: superficie y habitaciones
X = [
    [60, 2],
    [80, 3],
    [100, 4],
    [120, 4],
    [140, 5],
    [160, 5],
]

# Etiquetas: precios de ejemplo en euros
y = [
    120000,
    160000,
    200000,
    230000,
    270000,
    300000,
]

# Crear el modelo
modelo = KNeighborsRegressor(n_neighbors=3)

# Entrenar el modelo
modelo.fit(X, y)

# Nueva vivienda: 110 m2 y 4 habitaciones
nueva_vivienda = [[110, 4]]

# Realizar prediccion
prediccion = modelo.predict(nueva_vivienda)

print("MODELO KNN ENTRENADO")
print("--------------------")
print("Ejemplos de entrenamiento:", len(X))
print("Vecinos utilizados:", modelo.n_neighbors)
print("Superficie:", nueva_vivienda[0][0], "m2")
print("Habitaciones:", nueva_vivienda[0][1])
print("Precio estimado:", round(prediccion[0], 2), "euros")
