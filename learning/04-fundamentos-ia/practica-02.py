# MODULO 04 - LECCION 02
# Clasificacion de sistemas de inteligencia artificial

sistemas = [
    {
        "nombre": "Traductor automatico",
        "tipo": "IA estrecha"
    },
    {
        "nombre": "Generador de texto",
        "tipo": "IA generativa"
    },
    {
        "nombre": "Reconocimiento facial",
        "tipo": "IA estrecha"
    },
    {
        "nombre": "Sistema hipotetico con capacidades intelectuales generales",
        "tipo": "IA general (AGI)"
    }
]

print("CLASIFICACION DE SISTEMAS DE IA")
print("--------------------------------")

for sistema in sistemas:
    print("Sistema:", sistema["nombre"])
    print("Categoria:", sistema["tipo"])
    print()

print("Total de sistemas:", len(sistemas))
