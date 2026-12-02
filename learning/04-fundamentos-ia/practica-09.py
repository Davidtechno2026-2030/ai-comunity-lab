# MODULO 04 - LECCION 09
# Evaluacion didactica de un clasificador

reales = ["spam", "normal", "spam", "normal", "spam", "normal"]
predicciones = ["spam", "normal", "normal", "normal", "spam", "spam"]

correctas = sum(
    real == prediccion
    for real, prediccion in zip(reales, predicciones)
)

total = len(reales)
accuracy = correctas / total

verdaderos_positivos = sum(
    real == "spam" and pred == "spam"
    for real, pred in zip(reales, predicciones)
)

falsos_positivos = sum(
    real != "spam" and pred == "spam"
    for real, pred in zip(reales, predicciones)
)

falsos_negativos = sum(
    real == "spam" and pred != "spam"
    for real, pred in zip(reales, predicciones)
)

precision = verdaderos_positivos / (
    verdaderos_positivos + falsos_positivos
)

recall = verdaderos_positivos / (
    verdaderos_positivos + falsos_negativos
)

print("EVALUACION DEL CLASIFICADOR")
print("---------------------------")
print("Predicciones correctas:", correctas, "de", total)
print("Accuracy:", round(accuracy, 2))
print("Precision:", round(precision, 2))
print("Recall:", round(recall, 2))

print("\nLIMITACIONES")
print("- Los datos pueden contener errores.")
print("- El modelo puede aprender patrones equivocados.")
print("- Los resultados dependen de los datos utilizados.")
