import json


def agregar_postulacion(lista):
    empresa = input("empresa: ").strip()
    puesto = input("puesto: ").strip()
    estado = input("estado: ").strip().lower()

    nueva = {
        "empresa": empresa,
        "puesto": puesto,
        "estado": estado,
    }
    lista.append(nueva)
    guardar_postulaciones(lista)
    print(f"postulacion en {empresa} guardada exitosamente")


def ver_postulaciones(lista):
    if len(lista) == 0:
        print("no hay postulaciones registradas")
    else:
        print("\n--- postulaciones registradas ---")
        for numero, postulacion in enumerate(lista, start=1):
            print(
                f"{numero}. Empresa: {postulacion['empresa']}, Puesto: {postulacion['puesto']}, Estado: {postulacion['estado']}")


def buscar_empresa(lista):
    busqueda = input(
        "ingresa el nombre de la empresa a buscar: ").strip().lower()
    encontrada = False
    for postulacion in lista:
        if postulacion["empresa"].lower() == busqueda:
            print(
                f"Empresa: {postulacion['empresa']}, Puesto: {postulacion['puesto']}, Estado: {postulacion['estado']}")
            encontrada = True
    if not encontrada:
        print(f"No se encontraron postulaciones para la empresa '{busqueda}'")


def cargar_postulaciones():
    try:
        with open("postulaciones.json", "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []


def guardar_postulaciones(lista):
    with open("postulaciones.json", "w", encoding="utf-8") as archivo:
        json.dump(lista, archivo, indent=4, ensure_ascii=False)


def pedir_numero(mensaje):
    while True:
        try:
            numero = int(input(mensaje))
            return numero
        except ValueError:
            print("Error: debes escribir un número entero válido.")


def actualizar_estado(lista):
    if len(lista) == 0:
        print("no hay postulaciones registradas")
        return
    ver_postulaciones(lista)
    numero = pedir_numero("ingresa el numero de la postulacion a actualizar: ")
    if 1 <= numero <= len(lista):
        nuevo_estado = input("ingresa el nuevo estado: ").strip().lower()
        # -1 porque las listas empiezan en 0
        lista[numero - 1]["estado"] = nuevo_estado
        guardar_postulaciones(lista)
        print("Estado actualizado correctamente.")
    else:
        print("Error: número de postulacion inválido.")


postulaciones = cargar_postulaciones()
while True:
    print("\n--- gestor de postulaciones ---")
    print("1. agregar postulacion")
    print("2. ver postulaciones")
    print("3. buscar por empresas")
    print("4. Actualizar estado")
    print("5. Salir")
    opcion = input("Selecciona una opción (1-5): ").strip()
    if opcion == "1":
        agregar_postulacion(postulaciones)
    elif opcion == "2":
        ver_postulaciones(postulaciones)
    elif opcion == "3":
        buscar_empresa(postulaciones)
    elif opcion == "4":
        actualizar_estado(postulaciones)
    elif opcion == "5":
        print("Éxito en tus postulaciones, hasta luego.")
        break
    else:
        print("opcion invalida o no disponible, intenta nuevamente")
