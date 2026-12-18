postulaciones = []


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
    print(f"postulacion en {empresa} guardada exitosamente")


def ver_postulaciones(lista):
    if len(lista) == 0:
        print("no hay postulaciones registradas")
    else:
        print("\n--- postulaciones registradas ---")
        for numero, postulacion in enumerate(lista, start=1):
            print(
                f"{numero}. Empresa: {postulacion['empresa']}, Puesto: {postulacion['puesto']}, Estado: {postulacion['estado']}")


while True:
    print("\n--- gestor de postulaciones ---")
    print("1. agregar postulacion")
    print("2. ver postulaciones")
    print("3. buscar por empresas")
    print("4. salir")
    opcion = input("selecciona una opcion(1-4): ").strip()
    if opcion == "1":
        agregar_postulacion(postulaciones)
    elif opcion == "2":
        ver_postulaciones(postulaciones)
    elif opcion == "4":
        print("exito en tus postulaciones, hasta luego")
        break
    else:
        print("opcion invalida o no disponible, intenta nuevamente")
