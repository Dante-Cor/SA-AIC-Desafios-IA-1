#Input para ingresar la cadena o numero
entrada = input("Ingrese una palabra o numero: ")

#Definimos la funcion palindromo
def palindromo(valor):

    texto = str(valor)#Conversion de stringe/cadena
    return texto == texto[::-1]#Compara si el texto es igual al texto invertido

#La salida de si es o no es un palindromo
if palindromo(entrada):
    print(f"'{entrada}' es un palindromo")
else:
    print(f"'{entrada}' no es un palindromo")

#La IA me ayudo a poder determinar como comparar el texto usando ::-1