#FIZZ BUZZ

"""El famoso "FIZZ BUZZ"
Escribe un programa que muestre por consola (con un print) los números del 1 al 100
(ambos incluidos y con un salto de línea entre cada impresión), sustituyendo lo
siguiente:
Mútliplos de 3 por la palabra "fizz"
Mútliplos de 5 por la palabra "buzz"
Mútliplos de 3 y 5 por la palabra "fizzbuzz".

En el siguiente programa se muestran 4 diferentes formas de hacerlo, además se agrega un
menú sencillo para consola."""

#Autor: ERICK ANDRE MARTINEZ DE ANDA

#Versión 1


#Método 1:	 La forma más utilizada
#Líneas de código sin contar def: 9 
def fizzbuzzMasUsado():
	for i in range(1, 101):
	    if i % 3 == 0 and i % 5 == 0:
	        print("FizzBuzz")
	    elif i % 3 == 0:
	        print("Fizz")
	    elif i % 5 == 0:
	        print("Buzz")
	    else:
	        print(i)


#Método 2: Similar al anterior pero optimiza la memoria, es eficiente y entendible
"""Aquí se minimizan las operaciones de módulo (%). En lugar de calcular %3 y %5 
	siempre, se prioriza %15, siendo este el mínimo común múltiplo de 3 y 5.
	Esto hace el código más eficiente y entendible."""
#Líneas de código sin contar def: 9 
def fizzbuzzMemoria():
	for i in range(1, 101):
	    if i % 15 == 0:
	        print("FizzBuzz")
	    elif i % 3 == 0:
	        print("Fizz")
	    elif i % 5 == 0:
	        print("Buzz")
	    else:
	        print(i)

#Método 3: Code golf o menor número de caracteres y/o líneas
"""Aquí se aprovecha que "" or i devuelve el número cuando no aplica ninguna condición.
Es muy compacto pero menos legible."""
#Líneas de código sin contar def: 1
def fizzbuzzCodeGolf():
	for i in range(1,101):print("Fizz"*(i%3==0)+"Buzz"*(i%5==0)or i)

#Método 4: 
"""En este caso se reinician contadores, en ves de realizar divisiones, cambiando operaciones
por iteración, aunque en Python la diferencia es pequeña, ya que el "cuello de botella" se encuentra
en la impresión, en lenguajes compilados cómo C, está técnica da una ventaja notable"""
#Líneas de código sin contar def: 15
def fizzBuzzVeloz():
	f, b = 0, 0
	for i in range(1, 101):
	    f += 1
	    b += 1
	    if f == 3 and b == 5:
	        print("FizzBuzz")
	        f, b = 0, 0
	    elif f == 3:
	        print("Fizz")
	        f = 0
	    elif b == 5:
	        print("Buzz")
	        b = 0
	    else:
	        print(i)



#Menú
def menu():
	print("1.	Fizz Buzz mas usado")
	print("2.	Fizz Buzz de memoria")
	print("3.	Fizz Buzz estilo Code Golf")
	print("4.	Fizz Buzz con mayor velocidad de ejecucion")
	entrada = input("Elige una opción: 	")
	print(" ")

	match entrada:
		case "1":
			print("Fizz Buzz mas usado")
			fizzbuzzMasUsado()
		case "2":
			print("Fizz Buzz de memoria")
			fizzbuzzMemoria()
		case "3":
			print("FizzBuzz estilo Code Golf")
			fizzbuzzCodeGolf()
		case "4":
			print("Fizz Buzz con mayor velocidad de ejecucion")
			fizzBuzzVeloz()
		case _ :
			menu()
	menu()
menu()











