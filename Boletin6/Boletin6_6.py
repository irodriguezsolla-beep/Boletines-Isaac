
palabra = input("Escribe una plabra: ")
lista = list(palabra)
revers_palabra = palabra
reverse = list(revers_palabra)
reverse.reverse()
if lista == reverse:
    print("La palabra " + palabra + " es palíndromo.")
else:
    print("La palabra " + palabra + " no es palíndromo.")