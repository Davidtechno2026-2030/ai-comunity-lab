# MODULO 05 - PRACTICA 10
# Evaluacion de un clasificador

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    confusion_matrix
)

# 0 = NORMAL
# 1 = SPAM

valores_reales = [0, 0, 1, 1, 0, 1, 0, 1]
predicciones = [0, 0, 1, 0, 0, 1, 1, 1]

exactitud = accuracy_score(valores_reales, predicciones)
precision = precision_score(valores_reales, predicciones)
exhaustividad = recall_score(valores_reales, predicciones)
matriz = confusion_matrix(valores_reales, predicciones)

print("EVALUACION DEL MODELO")
print("---------------------")
print("Exactitud:", round(exactitud, 2))
print("Precision:", round(precision, 2))
print("Exhaustividad:", round(exhaustividad, 2))

print("\nMATRIZ DE CONFUSION")
print(matriz)

print("\nINTERPRETACION")
print("Verdaderos negativos:", matriz[0][0])
print("Falsos positivos:", matriz[0][1])
print("Falsos negativos:", matriz[1][0])
print("Verdaderos positivos:", matriz[1][1])
