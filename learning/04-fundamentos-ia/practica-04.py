# MODULO 04 - LECCION 04
# Creacion y analisis de un dataset

libros = [
    {"nombre": "Libro A", "paginas": 120, "anio": 2020, "genero": "Ciencia"},
    {"nombre": "Libro B", "paginas": 300, "anio": 2018, "genero": "Historia"},
    {"nombre": "Libro C", "paginas": 200, "anio": 2023, "genero": "Ciencia"},
    {"nombre": "Libro D", "paginas": 150, "anio": 2021, "genero": "Historia"}
]

print("DATASET DE LIBROS")
print("-----------------")

for libro in libros:
    print(libro)

total = len(libros)
promedio = sum(libro["paginas"] for libro in libros) / total

print("\nESTADISTICAS")
print("Cantidad de libros:", total)
print("Promedio de paginas:", promedio)

print("\nCARACTERISTICAS:")
print("- Paginas")
print("- Anio")

print("\nETIQUETA:")
print("- Genero")
