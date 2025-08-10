#Grace Estefania Ramos Cortez 240414
#Calcular la suma de n numeros ingresados por teclado 


suma=0
n=int (input("cuantos numeros quieres ingresar: "))
for num in range(n):
    num= int(input("Ingrese un numero por teclado: "))
    suma+= num

print(f"El resultado de la suma es {suma}")