# calculadora.py

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: No se puede dividir entre 0"
    return a / b


def main():
    while True:
        print("\n=== Calculadora en Python ===")
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Salir")

        opcion = input("Elige una opción (1-5): ")

        if opcion == "5":
            print("👋 ¡Gracias por usar la calculadora! Hasta luego.")
            break  # sale del bucle y termina el programa

        if opcion not in ["1", "2", "3", "4"]:
            print("❌ Opción no válida. Intenta de nuevo.")
            continue  # vuelve al inicio del ciclo

        try:
            a = float(input("Introduce el primer número: "))
            b = float(input("Introduce el segundo número: "))
        except ValueError:
            print("❌ Por favor ingresa solo números.")
            continue  # vuelve a pedir una opción válida

        if opcion == "1":
            print(f"✅ Resultado: {sumar(a, b)}")
        elif opcion == "2":
            print(f"✅ Resultado: {restar(a, b)}")
        elif opcion == "3":
            print(f"✅ Resultado: {multiplicar(a, b)}")
        elif opcion == "4":
            print(f"✅ Resultado: {dividir(a, b)}")


if __name__ == "__main__":
    main()
