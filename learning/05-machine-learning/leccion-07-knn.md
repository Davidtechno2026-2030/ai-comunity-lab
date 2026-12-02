# Lección 07 - K-Nearest Neighbors (KNN)

## 1. ¿Qué es KNN?

K-Nearest Neighbors es un algoritmo de Machine Learning que realiza predicciones utilizando los ejemplos de entrenamiento más cercanos.

## 2. Funcionamiento

1. Recibe un nuevo ejemplo.
2. Calcula su distancia respecto a los ejemplos conocidos.
3. Selecciona los K vecinos más próximos.
4. Utiliza sus categorías para decidir la clasificación.

## 3. Parámetro n_neighbors

Indica cuántos vecinos se utilizan.

Por ejemplo, n_neighbors=3 utiliza los tres vecinos más próximos.

## 4. Escalado de características

StandardScaler transforma las características para que tengan una escala comparable.

Esto es importante porque KNN utiliza distancias y una característica con valores mucho mayores podría dominar el cálculo.

## 5. Limitaciones

KNN puede ser sensible a las características, al escalado y al número de vecinos seleccionado.

## Resumen

KNN clasifica ejemplos nuevos utilizando la información de sus vecinos más próximos.
