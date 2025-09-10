print("PROGRAMITA QUE CALCULA DOS NUMEROS INGRESADOS POR TECLADO: ")
print("-----------------------------------------------")
#CAPTURA DE LA INFORMACION
try:
	numero1 = int(input("Ingresar el valor 1: "))
	numero2 = int(input("Ingresar el valor 2: "))

	#PROCESAMIENTO DE LA INFORMACION
	numero3 = numero1 + numero2

	#MOSTRAR LOS RESULTADOS DEL PROCESAMIENTO
	print("--------------------------------------------------")
	print("El resultado de la operacion es: " + str(numero3))
except ValueError:
	print("Debes escribir valores numericos, no se aceptan letras")
