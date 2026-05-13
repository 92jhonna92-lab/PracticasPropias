##Notas y calificacion
n1,n2,n3=map(int,input("Ingrese notas sepradas con espacio: ").split())
suma=n1+n2+n3
promedio=suma/3
if promedio>51:
    print(f"El promedio de las 3 notas es:  {promedio} \nAprobado")
else:
    print(f"El promedio es: {promedio}, \nReprobado")