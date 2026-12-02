# Lección 10 - Proyecto práctico de Machine Learning

## 1. Objetivo del proyecto

Aplicar los conocimientos del módulo mediante un clasificador capaz de identificar especies de flores a partir de sus medidas.

## 2. Conjunto de datos Iris

El proyecto utiliza el conjunto de datos Iris incluido en scikit-learn.

Contiene:
- 150 muestras.
- 4 características por muestra.
- 3 especies: setosa, versicolor y virginica.

Las características son la longitud y anchura del sépalo y del pétalo.

## 3. Preparación de datos

Los datos se dividen en dos conjuntos:
- Entrenamiento: 80 %.
- Prueba: 20 %.

La división estratificada conserva la proporción de las especies.

## 4. Entrenamiento del modelo

Se utiliza un flujo de trabajo con:
- StandardScaler para normalizar las características.
- KNeighborsClassifier con 5 vecinos.
- Pipeline para encadenar la preparación y el modelo.

## 5. Evaluación

Se utiliza accuracy_score y classification_report para evaluar las predicciones sobre datos de prueba.

## 6. Predicción

El programa también permite clasificar una nueva muestra a partir de cuatro medidas introducidas como características.

## 7. Resultado del proyecto

En la ejecución realizada:
- Muestras de entrenamiento: 120.
- Muestras de prueba: 30.
- Exactitud obtenida: 0.9333 (93,33 %).

## 8. Conclusión

El proyecto integra preparación de datos, división entrenamiento-prueba, normalización, entrenamiento, predicción y evaluación.

Los resultados corresponden a una ejecución concreta y pueden variar según la división de los datos.
