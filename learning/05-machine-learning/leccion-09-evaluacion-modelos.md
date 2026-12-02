# Lección 09 - Evaluación de modelos

## 1. ¿Por qué evaluar?

La evaluación permite comprobar cómo funciona un modelo con datos que no ha utilizado durante el entrenamiento.

## 2. Exactitud (Accuracy)

Mide la proporción de predicciones correctas respecto al total.

## 3. Precisión (Precision)

Mide cuántas predicciones positivas realizadas por el modelo son realmente positivas.

## 4. Exhaustividad (Recall)

Mide cuántos casos positivos reales consigue identificar el modelo.

## 5. Matriz de confusión

Organiza las predicciones en:
- Verdaderos positivos.
- Verdaderos negativos.
- Falsos positivos.
- Falsos negativos.

## 6. Scikit-learn

Funciones utilizadas:
- accuracy_score()
- precision_score()
- recall_score()
- confusion_matrix()

## Resumen

Las métricas permiten analizar distintos aspectos del rendimiento de un modelo. Una sola métrica no siempre es suficiente para evaluar su calidad.
