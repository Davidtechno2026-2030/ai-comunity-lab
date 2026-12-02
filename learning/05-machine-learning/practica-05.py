# MODULO 05 - PRACTICA 05
# Separacion de entrenamiento y prueba

from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor

X = [
    [40], [50], [60], [70], [80],
    [90], [100], [110], [120], [130],
    [140], [150], [160], [170], [180],
    [190], [200], [210], [220], [230]
]

y = [
    80000, 100000, 120000, 140000, 160000,
    180000, 200000, 220000, 240000, 260000,
    280000, 300000, 320000, 340000, 360000,
    380000, 400000, 420000, 440000, 460000
]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

modelo = KNeighborsRegressor(n_neighbors=3)
modelo.fit(X_train, y_train)

predicciones = modelo.predict(X_test)

print("ENTRENAMIENTO Y PRUEBA")
print("----------------------")
print("Ejemplos totales:", len(X))
print("Entrenamiento:", len(X_train))
print("Prueba:", len(X_test))

print("\\nRESULTADOS DE PRUEBA")

for real, predicho in zip(y_test, predicciones):
    print("Precio real:", real, "| Prediccion:", round(predicho, 2))

print("\\nPrediccion para vivienda de 125 m2:")
print(round(modelo.predict([[125]])[0], 2), "euros")
