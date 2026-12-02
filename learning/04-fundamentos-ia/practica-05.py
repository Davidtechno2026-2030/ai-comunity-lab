# MODULO 04 - LECCION 05
# Ejemplo didactico de clasificacion supervisada

mensajes = [
    {"texto": "Gana un premio ahora", "etiqueta": "spam"},
    {"texto": "Reunion mañana a las diez", "etiqueta": "normal"},
    {"texto": "Reclama tu regalo", "etiqueta": "spam"},
    {"texto": "Te envio el documento", "etiqueta": "normal"}
]

print("EJEMPLOS ETIQUETADOS")
print("--------------------")

for mensaje in mensajes:
    print(mensaje["texto"], "->", mensaje["etiqueta"])

def clasificar(texto):
    palabras_spam = ["premio", "regalo", "gana"]
    texto = texto.lower()

    for palabra in palabras_spam:
        if palabra in texto:
            return "spam"

    return "normal"

print("\nNUEVAS PREDICCIONES")
print("-------------------")

pruebas = [
    "Has ganado un premio",
    "Tenemos una reunion mañana",
    "Reclama tu regalo"
]

for texto in pruebas:
    print(texto, "->", clasificar(texto))

print("\nNota: se utilizan reglas programadas, no entrenamiento real.")
