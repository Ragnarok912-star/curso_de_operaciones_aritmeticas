#Potencia:

def potencia(num1: int, exponente: int):
    print("Función para calcular la potencia de un número entero.")
    return print(f"La potencia es: {num1 ** exponente}") #Retornamos el resultado de num1 elevado a exponente

potencia(int(input("Ingrese numero 1: ")), int(input("Ingrese numero 2: ")))
