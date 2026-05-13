##calculadora basica
continuar="y"

while continuar.lower()=="y":
    
        n1=(int(input("Ingrese un numero: ")))
        n2=(int(input("Ingrese un numero: ")))
        op=input("Ingresa la operacion que quieras: + , - , * , / ")
        if op=="+":
            s=n1+n2
            print(f"La suma de los numeros {n1} y {n2} es: \n{s}")
        elif op=="-":
            s=n1-n2
            print(f"La resta de los numeros {n1} y {n2} es: \n{s}")
        elif op=="*":
            s=n1*n2
            print(f"La multiplicacion de los numeros {n1} y {n2} es: \n{s}")
        elif op=="/":
            s=n1/n2
            print(f"La division de los numeros {n1} y {n2} es: \n{s}")
        else:
            print("Operacion invalida.Revisa")
        continuar=input("Quieres continuar aprieta Y: ")
print("Programa finalizado")