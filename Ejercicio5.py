#Grace Estefania Ramos Cortez 240414
#

num = int(input("¿Cuántos números deseas ingresar? "))
suma = 0


for n in range(num):
    numero = float(input(f"Ingrese el número {n + 1}: "))
    suma += numero


media = suma / num
print(f"La media aritmética es:  {media}")