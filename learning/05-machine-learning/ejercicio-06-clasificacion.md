# Ejercicio 06 - Clasificación

## Síntesis de aprendizaje

La clasificación es una técnica de Machine Learning que permite asignar categorías a nuevos ejemplos.

La clasificación binaria trabaja con dos categorías, como normal y spam.

Scikit-learn proporciona LogisticRegression:
- fit() entrena el modelo.
- predict() predice una categoría.
- predict_proba() calcula probabilidades estimadas.

## Práctica realizada

Práctica 07: entrenamiento de un clasificador de mensajes con LogisticRegression.

Se utilizaron dos características ficticias:
- Número de palabras promocionales.
- Número de enlaces.

Resultados:
- [0, 0]: NORMAL, probabilidad de spam 1,36 %.
- [5, 4]: SPAM, probabilidad de spam 97,81 %.
- [2, 1]: NORMAL, probabilidad de spam 18,05 %.

El modelo se entrenó y realizó las predicciones correctamente.

Los datos son ficticios y tienen una finalidad exclusivamente educativa.
