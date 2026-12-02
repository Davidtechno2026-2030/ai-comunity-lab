# Lección 04 - Entrenamiento y prueba de modelos

## 1. Entrenamiento

Es el proceso mediante el cual un algoritmo utiliza ejemplos para ajustar un modelo.

## 2. Datos de prueba

Son ejemplos que se reservan para comprobar el rendimiento del modelo con datos que no ha utilizado durante el entrenamiento.

## 3. train_test_split

Scikit-learn proporciona train_test_split para dividir los datos.

Parámetros importantes:
- test_size: proporción reservada para prueba.
- random_state: semilla que permite reproducir la división.

## 4. Sobreajuste

Ocurre cuando un modelo se adapta demasiado a los datos de entrenamiento y no generaliza bien ante datos nuevos.

## 5. Flujo de trabajo

1. Preparar el dataset.
2. Separar características y objetivo.
3. Dividir entrenamiento y prueba.
4. Entrenar el modelo.
5. Evaluar el resultado.

## Resumen

La evaluación con datos separados permite comprobar si un modelo puede generalizar más allá de los ejemplos utilizados para entrenarlo.
