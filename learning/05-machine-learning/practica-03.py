# MODULO 05 - PRACTICA 03
# Tipos de aprendizaje automatico

ejemplos = [
    {
        "nombre": "Detectar correos spam",
        "tipo": "supervisado"
    },
    {
        "nombre": "Agrupar clientes por comportamiento",
        "tipo": "no supervisado"
    },
    {
        "nombre": "Aprender a jugar mediante recompensas",
        "tipo": "por refuerzo"
    },
    {
        "nombre": "Predecir el precio de una vivienda",
        "tipo": "supervisado"
    },
    {
        "nombre": "Encontrar grupos de documentos similares",
        "tipo": "no supervisado"
    }
]

for ejemplo in ejemplos:
    print("Ejemplo:", ejemplo["nombre"])
    print("Tipo:", ejemplo["tipo"])
    print("-------------------------")

print("Total de ejemplos:", len(ejemplos))
