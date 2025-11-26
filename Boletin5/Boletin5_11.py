while True:
    n = int(input("Dime un número:"))
    if n == 0:
        print("Programa rematado.")
        break
    print("Táboa de multiplicar do ",n,":")
    for i in range(1,11):
      x = n * i
      print(n,"*",i,"=",x)
