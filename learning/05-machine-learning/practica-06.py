# MODULO 05 - PRACTICA 06
# Regresion lineal con scikit-learn

from sklearn.linear_model import LinearRegression

# Datos ficticios de viviendas
X = [
    [40], [50], [60], [70], [80],
    [90], [100], [110], [120], [140]
]

y = [
    100000, 120000, 140000, 160000, 180000,
    200000, 220000, 240000, 260000, 300000
]

# Crear y entrenar el modelo
modelo = LinearRegression()
modelo.fit(X, y)

# Consultar lo aprendido
print("REGRESION LINEAL")
print("----------------")
print("Coeficiente:", modelo.coef_[0])
print("Intercepto:", modelo.intercept_)

# Realizar predicciones
superficies = [[75], [125], [150]]
predicciones = modelo.predict(superficies)

print("\nPREDICCIONES")

for superficie, precio in zip(superficies, predicciones):
    print(
        "Superficie:", superficie[0], "m2",
        "| Precio estimado:", round(precio, 2), "euros"
    )
