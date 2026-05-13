##Año biciesto
continuar="y"
while continuar.lower()=="y":
    año=int(input("Ingrese año: "))
    if (año%4==0) or (año%400==0 and año%100!=0):
        print(f"El año {año} es biciesto")
    else:
        print(f"El año {año} no es biciesto")
    continuar=input("Deseas continuar? Presiona Y: ")
print("Programa finalizado")