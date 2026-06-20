#Division:

def dividir(num1: int, num2: int):
    
    while True:
        
        if num2 == 0:
            print("Error: No se puede dividir por cero. Por favor, ingrese un divisor diferente de cero.")
            num2 = int(input("Ingrese numero 2: "))
        else:
            print("Función para dividir dos números enteros.")
            return print(f"La división es: {num1 // num2}")
            break
 
dividir(int(input("Ingrese numero 1: ")), int(input ("Ingrese numero 2: ")))