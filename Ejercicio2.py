#Grace Estefania Ramos Cortez 240414
#Calcular la suma de 4 numeros introducidos por teclado 

suma=0
for num in range(1,5):
    num= int(input("Ingrese un numero por teclado: "))
    suma+= num

print(f"El resultado de la suma es {suma}")
