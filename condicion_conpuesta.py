#Condiciones compuestas
import time
import os

def sumpromedio (notas: list) -> list:
    if not notas:
           return 0.0
    else:
        return sum(notas) / len(notas)

print ("================================")
print ("Sistema de promedios de notas")
print ("================================")


nombre = input("Ingrese nombre de estudiante: ")
print (f"Hola, {nombre}  Bienvenido al sistema para calcular el promedio de tus notas. A continuacion ingresa la cantidad de notas... ")
time.sleep(1.0)
os.system('clear')

cantnotas = int(input("Ingrese Cantidad de notas a calcular: "))
notas = []

for i in range(cantnotas):
    nota = float(input(f"Ingrese nota {i+1}: "))
    notas.append(nota)

promedio = sumpromedio(notas)


if promedio >= 7.0:
       print (f"Felicidades {nombre}, tu promedio es: {promedio} y has aprobado el curso.")
elif promedio >= 5.0:
       print (f"{nombre}, tu promedio es: {promedio} y has aprobado el curso, pero debes esforzarte mas.")
else:
       print (f"{nombre}, tu promedio es: {promedio} y has reprobado el curso, debes estudiar mas.")
