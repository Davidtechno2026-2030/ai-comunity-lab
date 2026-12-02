# Lección 08 - Árboles de decisión

## 1. ¿Qué es un árbol de decisión?

Es un algoritmo de Machine Learning que aprende reglas para tomar decisiones y clasificar ejemplos.

## 2. Componentes

- Raíz: primer nodo del árbol.
- Nodos: condiciones que se evalúan.
- Ramas: caminos posibles.
- Hojas: resultados o categorías finales.

## 3. DecisionTreeClassifier

Scikit-learn proporciona DecisionTreeClassifier para entrenar árboles de decisión de clasificación.

Métodos principales:
- fit(): entrena el árbol.
- predict(): realiza predicciones.
- predict_proba(): calcula probabilidades estimadas.

## 4. Profundidad

El parámetro max_depth limita la profundidad del árbol y ayuda a controlar su complejidad.

## 5. Limitaciones

Un árbol demasiado complejo puede aprender detalles específicos del entrenamiento y producir sobreajuste.

## Resumen

Los árboles de decisión aprenden reglas a partir de datos y las utilizan para asignar categorías a nuevos ejemplos.
