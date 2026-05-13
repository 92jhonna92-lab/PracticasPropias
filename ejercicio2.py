##Clasificacion de edades
edad=int(input("Ingrese una edad: "))
if edad<12 and edad>0:
    print("Es un niño")
elif edad>12 and edad<18:
    print("Adolescente")
elif edad>17 and edad<65:
    print("adulto")
elif edad>64 and edad<110:
    print("adulto mayor")
else:
    print("Edad invalida.Revisa")