#define la funcion de longitud
def longitud(cadena): 
    contador = 0 #iniciamos un contador de 0
    for _ in cadena: #Con el _ recorremos cada caracter de la cadena 
        contador += 1 #Se va sumando 1 cada que detecta un caracter en la cadena
    return contador #Regresa el total de la suma del contador 
#Ejemplo
texto = "electroencefalografista"
print("La longitud de la cadena es de", longitud(texto), "caracteres.") 

#La IA me recomendo el uso del _ para poder hacer el recorrido de la cadena