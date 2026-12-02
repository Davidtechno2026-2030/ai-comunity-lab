# MODULO 05 - PRACTICA 04
# Preparacion de datos con pandas

import pandas as pd

datos = {
    "superficie": [60, 80, 100, 120, 140],
    "habitaciones": [2, 3, 4, 4, 5],
    "antiguedad": [20, 15, 10, 8, 5],
    "precio": [120000, 160000, 200000, 230000, 270000]
}

df = pd.DataFrame(datos)

print("DATASET ORIGINAL")
print(df)

print("\\nINFORMACION DEL DATASET")
print(df.info())

print("\\nCARACTERISTICAS (FEATURES)")
X = df[["superficie", "habitaciones", "antiguedad"]]
print(X)

print("\\nOBJETIVO (TARGET)")
y = df["precio"]
print(y)

print("\\nVALORES AUSENTES")
print(df.isnull().sum())

print("\\nESTADISTICAS")
print(df.describe())
