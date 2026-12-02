# AI COMMUNITY LAB
# MODULO 04 - LECCION 01
# Aplicaciones de inteligencia artificial

aplicaciones = [
    {
        "nombre": "Asistente virtual",
        "funcion": "Interpreta preguntas y genera respuestas",
        "tipo": "Procesamiento del lenguaje"
    },
    {
        "nombre": "Reconocimiento de imagenes",
        "funcion": "Identifica objetos en fotografias",
        "tipo": "Vision artificial"
    },
    {
        "nombre": "Filtro de spam",
        "funcion": "Clasifica correos electronicos",
        "tipo": "Clasificacion"
    }
]

print("================================")
print(" APLICACIONES DE INTELIGENCIA IA")
print("================================")

for aplicacion in aplicaciones:
    print("\nNombre:", aplicacion["nombre"])
    print("Funcion:", aplicacion["funcion"])
    print("Tecnologia:", aplicacion["tipo"])

print("\n================================")
print(" PROGRAMACION TRADICIONAL")
print("================================")

numero1 = 5
numero2 = 5

resultado = numero1 + numero2

print("Operacion:", numero1, "+", numero2)
print("Resultado:", resultado)

print("\n================================")
print(" ANALISIS DE DATOS")
print("================================")

ejemplos = [2, 4, 6, 8, 10]

promedio = sum(ejemplos) / len(ejemplos)

print("Datos:", ejemplos)
print("Cantidad:", len(ejemplos))
print("Promedio:", promedio)

print("\nLa IA puede utilizar datos para aprender patrones.")
print("Este programa es una demostracion, no un modelo entrenado.")
