print("=======================================")
print("            MI CALCULADORA             ")
print("=======================================")

while True:
    print("")
    print("¿QUE OPERACION QUIERES HACER?")
    print("a.sumar")
    print("b.restar")
    print("c.salir")
    print(".............................")

    opcion =input("Elige una opcion:")

    if opcion == "a":
      num1 = input("ingrsa el primer numero")
      num1 = int(num1)
      num2 = input("ingresa el segundo numero")
      num2 = int(num2)
      print("el resultado de la suma es:",num1+num2)
    elif opcion == "b":
      num1 = input("ingrasa el primer numero")
      num1 = int(num1)
      num2 = input("ingresa el segundo numero")
      num2 = int (num2)
      print("el resultado de la resta es:",num1-num2)
    elif opcion == "c":
       num1 = input("ingrsa el primer numero")
       num1 = int(num1)
       num2 = input("ingrsa el segundo numero")
       num2 = int(num2)
       print("el resultado de la multiuplicacion es:",num1*num2)
    elif opcion == "d":
       num1 = input("ingrasa el primer numero")
       num1 = int(num1)
       num2 = input("ingresa el segundo numero")
       num2 = int(num2)
       print("el resultado de la division es:",num1/num2)
    elif opcion == "e":
       num1 = input("ingresa el primer numero")
       num1 = int(num1)
       num2 = input("ingresa el segfundo numero")
       num2 = int(num2)
       print("el resultado de la potencia es:",num1**num2)

    else:
         print("opcion incorecta.intenta nuevamente")


    print(".......................................")
    print("     hasta pronto                       ")
    print("........................................")
    