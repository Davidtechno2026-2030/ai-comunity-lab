# MODULO 04 - LECCION 03

tecnologias = {
    "Inteligencia artificial": [
        "Sistema experto",
        "Asistente virtual",
        "Reconocimiento de imagenes"
    ],
    "Machine Learning": [
        "Filtro de spam entrenado",
        "Prediccion de precios",
        "Clasificacion de datos"
    ],
    "Deep Learning": [
        "Red neuronal profunda",
        "Reconocimiento avanzado de imagenes",
        "Modelos de lenguaje"
    ]
}

print("IA, MACHINE LEARNING Y DEEP LEARNING")
print("------------------------------------")

for categoria, ejemplos in tecnologias.items():
    print("\n" + categoria)
    for ejemplo in ejemplos:
        print("-", ejemplo)

print("\nRELACION ENTRE CONCEPTOS")
print("Deep Learning forma parte de Machine Learning.")
print("Machine Learning forma parte de la IA.")
