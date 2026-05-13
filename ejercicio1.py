##Numero mayor
continuar="y"
while continuar.lower()=="y":
    a,b,c=map(int,input("Ingrese 3 numeros separados por espacio: ").split())
    print("los numeros son: ", a,b,c)
    if a>b and a>c:
        print("El primer numero es mayor")
    elif b>a and b>c:
        print("El segundo numero es mayor")
    else:
        print("El tercer numero es mayor")
    continuar=input("Desea continuar? presione Y")
print("Programa finalizado")