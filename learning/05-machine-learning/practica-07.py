# MODULO 05 - PRACTICA 07
# Clasificacion con LogisticRegression

from sklearn.linear_model import LogisticRegression

# Datos ficticios:
# [numero de palabras promocionales, numero de enlaces]
X = [
    [0, 0],
    [1, 0],
    [0, 1],
    [1, 1],
    [2, 0],
    [0, 2],
    [4, 3],
    [5, 2],
    [3, 5],
    [6, 4],
    [5, 5],
    [7, 3]
]

# 0 = normal, 1 = spam
y = [
    0, 0, 0, 0, 0, 0,
    1, 1, 1, 1, 1, 1
]

modelo = LogisticRegression()
modelo.fit(X, y)

# Nuevos ejemplos
nuevos_mensajes = [
    [0, 0],
    [5, 4],
    [2, 1]
]

predicciones = modelo.predict(nuevos_mensajes)
probabilidades = modelo.predict_proba(nuevos_mensajes)

print("CLASIFICADOR DE MENSAJES")
print("-----------------------")

for datos, clase, prob in zip(
    nuevos_mensajes,
    predicciones,
    probabilidades
):
    categoria = "SPAM" if clase == 1 else "NORMAL"

    print(
        "Caracteristicas:", datos,
        "| Categoria:", categoria,
        "| Probabilidad de spam:", round(prob[1] * 100, 2), "%"
    )
