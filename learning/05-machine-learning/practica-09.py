# MODULO 05 - PRACTICA 09
# Clasificacion con arboles de decision

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Datos ficticios:
# [horas de estudio, ejercicios realizados]
X = [
    [1, 2], [2, 3], [2, 4], [3, 5],
    [1, 1], [3, 4], [4, 6], [2, 2],
    [7, 8], [8, 9], [9, 10], [7, 9],
    [8, 7], [10, 10], [9, 8], [7, 7]
]

# 0 = categoria A
# 1 = categoria B
y = [
    0, 0, 0, 0, 0, 0, 0, 0,
    1, 1, 1, 1, 1, 1, 1, 1
]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

modelo = DecisionTreeClassifier(
    max_depth=3,
    random_state=42
)

modelo.fit(X_train, y_train)

predicciones = modelo.predict(X_test)

print("ARBOL DE DECISION")
print("-----------------")
print("Entrenamiento:", len(X_train))
print("Prueba:", len(X_test))
print("Profundidad:", modelo.get_depth())
print("Exactitud:", round(accuracy_score(y_test, predicciones), 2))

nuevos = [[2, 3], [9, 9]]
resultados = modelo.predict(nuevos)

print("\nNUEVAS PREDICCIONES")

for datos, resultado in zip(nuevos, resultados):
    print(datos, "-> Categoria", resultado)
