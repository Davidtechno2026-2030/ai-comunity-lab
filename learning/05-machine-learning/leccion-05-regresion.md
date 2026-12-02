# Lección 05 - Regresión lineal

## 1. ¿Qué es la regresión?

Es una técnica de Machine Learning que permite predecir valores numéricos.

Ejemplos:
- Precios de viviendas.
- Temperaturas.
- Demanda de productos.
- Consumo energético.

## 2. Regresión lineal

La regresión lineal busca representar la relación entre una variable de entrada y un valor objetivo mediante una recta.

Su ecuación es:

y = mx + b

- x: variable de entrada.
- y: valor predicho.
- m: pendiente o coeficiente.
- b: intercepto.

## 3. LinearRegression

Scikit-learn incluye LinearRegression para entrenar modelos de regresión lineal.

El método fit() entrena el modelo y predict() genera predicciones.

## 4. Características del modelo

- coef_: contiene los coeficientes aprendidos.
- intercept_: contiene el intercepto.
- predict(): calcula predicciones.

## 5. Limitaciones

Una relación lineal no representa correctamente todos los problemas reales. La calidad de las predicciones depende de los datos y de la relación entre sus variables.

## Resumen

La regresión lineal permite aprender una relación matemática entre características y valores numéricos para realizar predicciones.
