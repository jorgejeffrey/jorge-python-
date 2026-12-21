def pedir_numero(mensaje):
    while True:

        try:
            numero = int(input(mensaje))
            return numero
        except ValueError:
            print("Error: debes escribir un número entero válido.")
