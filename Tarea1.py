#Funcion que elimina
def eliminar(arr):
    #Lista vacia para guardar elementos unicos y descartar duplicados
    resultado = []
    #Recorre los elementos del array y los guarda si aun no estan en la lista vacia
    for elemento in arr:
        if elemento not in resultado:
            resultado.append(elemento)
    return resultado
#ejemplo
arr = [1, 2, 2, 3, 4, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11, 12, 11, 10, 3, 13]
print(eliminar(arr)) 

#La IA me ayudo a determinar que una manera era meter los datos en una lista nueva en la que solo se agregue cuando el elemento no consida con algo ya existente en la lista#
