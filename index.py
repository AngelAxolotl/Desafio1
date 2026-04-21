#mi opcion con el que inicio donde uso el set donde no mantiene el orden original
#usando "SET"

def eliminar_duplicados(arr):
    return list(set(arr))
print(eliminar_duplicados([1, 2, 2, 3, 4, 4, 5]))
print(eliminar_duplicados([1, 2, 3, 4]))
print(eliminar_duplicados([1, 1, 1, 1, 3, 4, 4, 4, 5, 3, 2,]))

#Otra opcion recomendada por la IA donde mantiene el orden y es muy recomendado
def eliminar_duplicados(arr):
    resultado = []
    for elemento in arr:
        if elemento not in resultado:
            resultado.append(elemento)
    return resultado
print(eliminar_duplicados([3, 1, 2, 3, 2, 1]))
print(eliminar_duplicados(["a", "b", "a", "c"]))

#Otra opcion donde estuve practicando.
personas = [
    {"id": 1, "nombre": "Ana"},
    {"id": 2, "nombre": "Luis"},
    {"id": 1, "nombre": "Ana"},
]
#Aqui me ayudo con el ID para ya que es el que identifica
def eliminar_duplicados(arr):
    vistos = set()
    resultado = []

    for obj in arr:
        if obj["id"] not in vistos:
            vistos.add(obj["id"])
            resultado.append(obj)

    return resultado
print(eliminar_duplicados(personas))


