# MODULO 05 - PROYECTO FINAL
# Clasificador de flores Iris mediante Machine Learning

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Cargar los datos
datos = load_iris()

X = datos.data
y = datos.target

nombres = datos.target_names

# 2. Separar entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# 3. Crear el modelo
modelo = make_pipeline(
    StandardScaler(),
    KNeighborsClassifier(n_neighbors=5)
)

# 4. Entrenar
modelo.fit(X_train, y_train)

# 5. Evaluar
predicciones = modelo.predict(X_test)

exactitud = accuracy_score(y_test, predicciones)

print("PROYECTO FINAL - CLASIFICADOR IRIS")
print("----------------------------------")
print("Total de flores:", len(X))
print("Entrenamiento:", len(X_train))
print("Prueba:", len(X_test))
print("Exactitud:", round(exactitud, 4))

print("\nINFORME DE CLASIFICACION")
print(classification_report(
    y_test,
    predicciones,
    target_names=nombres
))

# 6. Clasificar un nuevo ejemplo
nueva_flor = [[5.1, 3.5, 1.4, 0.2]]

resultado = modelo.predict(nueva_flor)[0]

print("NUEVA PREDICCION")
print("Medidas:", nueva_flor[0])
print("Especie estimada:", nombres[resultado])
