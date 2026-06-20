#Programa para sumar numeros enteros

def sumar(num1: int, num2: int) -> int:
    """Función para sumar dos números enteros."""
    return print(f"La suma es: {num1 + num2}")


result = sumar(int(input("Ingrese numero 1: ")), int(input("Ingrese numero 2: ")))