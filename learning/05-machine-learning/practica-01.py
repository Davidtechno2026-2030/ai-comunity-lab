# MODULO 05 - LECCION 01
# Introduccion a Machine Learning

dataset = [
    {"superficie": 60, "habitaciones": 2, "precio": 120000},
    {"superficie": 80, "habitaciones": 3, "precio": 160000},
    {"superficie": 100, "habitaciones": 4, "precio": 210000},
    {"superficie": 120, "habitaciones": 4, "precio": 240000},
]

print("DATASET DE VIVIENDAS")
print("--------------------")

for vivienda in dataset:
    print(vivienda)

print("\\nCARACTERISTICAS (FEATURES)")
for vivienda in dataset:
    print(vivienda["superficie"], vivienda["habitaciones"])

print("\\nETIQUETAS (LABELS)")
for vivienda in dataset:
    print(vivienda["precio"])

print("\\nTotal de ejemplos:", len(dataset))
print("Caracteristicas: superficie y habitaciones")
print("Etiqueta: precio")
