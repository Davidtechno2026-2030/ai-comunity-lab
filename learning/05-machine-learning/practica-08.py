# MODULO 05 - PRACTICA 08
# Clasificacion con K-Nearest Neighbors

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score

# Datos ficticios:
# [horas de estudio, ejercicios realizados]
X = [
    [1, 2], [2, 3], [2, 4], [3, 5],
    [1, 1], [3, 4], [4, 6], [2, 2],
    [7, 8], [8, 9], [9, 10], [7, 9],
    [8, 7], [10, 10], [9, 8], [7, 7]
]

# 0 = necesita refuerzo
# 1 = progreso adecuado
y = [
    0, 0, 0, 0, 0, 0, 0, 0,
    1, 1, 1, 1, 1, 1, 1, 1
]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

modelo = make_pipeline(
    StandardScaler(),
    KNeighborsClassifier(n_neighbors=3)
)

modelo.fit(X_train, y_train)

predicciones = modelo.predict(X_test)

print("CLASIFICACION KNN")
print("-----------------")
print("Ejemplos de entrenamiento:", len(X_train))
print("Ejemplos de prueba:", len(X_test))
print("Exactitud:", round(accuracy_score(y_test, predicciones), 2))

nuevos = [[2, 3], [9, 9]]
resultados = modelo.predict(nuevos)

print("\nNUEVAS PREDICCIONES")

for datos, resultado in zip(nuevos, resultados):
    categoria = "PROGRESO ADECUADO" if resultado == 1 else "NECESITA REFUERZO"
    print(datos, "->", categoria)
