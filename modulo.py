#Modulo:

def modulo(num1: int, num2: int):
    if  num2 == 0 or num2 > num1:
        print("Error: No se puede calcular el módulo por cero o por un número mayor que el primer número. Por favor, ingrese un divisor diferente de cero y menor o igual al primer número.")
        num2 = int(input("Ingrese numero 2: "))
        print("Función para calcular el módulo de dos números enteros.")
        return print(f"El módulo es: {num1 % num2}")
modulo(int(input("Ingrese numero 1: ")), int(input("Ingrese numero 2: ")))