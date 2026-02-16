import random  # Importamos el módulo para generar aleatoriedad

def generar_password():
    print("--- Generador de Contraseñas Seguras ---")
    
    # 1. Estructura Lógica y Manejo de Errores (Unidad 3)
    try:
        longitud = int(input("Ingrese la longitud deseada (mínimo 8): "))
        
        # Validación de seguridad: Estructura condicional IF
        if longitud < 8:
            print("Error: Por seguridad, la longitud debe ser de al menos 8 caracteres.")
            return # Detiene la ejecución si no cumple
            
    except ValueError:
        print("Error: Debe ingresar un número entero válido.")
        return

    # Definición de variables (Cadenas de texto - Unidad 3)
    caracteres = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"
    password = ""

    # 2. Estructura Repetitiva (Bucle FOR - Unidad 3)
    # Este bucle se repite tantas veces como el valor de 'longitud'
    for i in range(longitud):
        # Seleccionamos un carácter al azar y lo acumulamos
        caracter_azar = random.choice(caracteres)
        password += caracter_azar

    # 3. Salida de resultados
    print(f"\nSu contraseña generada es: {password}")
    print("---------------------------------------")

# Ejecución del programa
generar_password()