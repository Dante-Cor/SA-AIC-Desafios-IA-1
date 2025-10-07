#definir la funcion de maximo y minimo
def max_min(arr):
    if not arr:#Verifica que el array tenga contenido 
        return None, None#Si no regresa None, none
    #toma el primer numero como maximo o minimo de manera provisional para compararlos con el resto de la lista
    max_val = arr[0]
    min_val = arr[0]
#Hace la comparacion apartir del segundo numero de la lista con respecto del primero y lo actualiza cuando encuentra el max o min
    for num in arr[1:]:
        if num > max_val:
            max_val = num
        if num < min_val:
            min_val = num

    return max_val, min_val
#Ejemplo
numeros = [6, 12, 1, 7, 4, 8]
maximo, minimo = max_min(numeros)
print("Máximo:", maximo)  
print("Mínimo:", minimo)  

#La IA me ayudo a poder determinar como hacer la comparacion de los numero