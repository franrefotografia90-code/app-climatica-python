"""Punto de entrada y menú principal de la aplicación climática."""


def mostrar_menu():
    """Muestra las opciones principales disponibles en la aplicación."""
    print("\n=== APP CLIMÁTICA ===")
    print("1. Registrar datos climáticos")
    print("2. Consultar registros por zona")
    print("3. Salir")


def registrar_datos():
    """Punto de entrada del flujo de registro (se completará en S1-02)."""
    print(
        "Registro seleccionado. "
        "La captura de datos se incorporará en la siguiente tarea."
    )


def consultar_por_zona():
    """Punto de entrada del flujo de consulta (se completará en Sprint 2)."""
    print(
        "Consulta por zona seleccionada. "
        "Esta funcionalidad se incorporará en el Sprint 2."
    )


def ejecutar_opcion(opcion):
    """Ejecuta la opción seleccionada.

    Devuelve False cuando se solicita salir y True en cualquier otro caso,
    para mantener activo el menú.
    """
    if opcion == "1":
        registrar_datos()
    elif opcion == "2":
        consultar_por_zona()
    elif opcion == "3":
        print("Saliendo de la aplicación. ¡Hasta pronto!")
        return False
    else:
        print("Opción no válida. Selecciona 1, 2 o 3.")

    return True


def main():
    """Inicia el menú y permite navegar hasta que el usuario salga."""
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ").strip()

        if not ejecutar_opcion(opcion):
            break


if __name__ == "__main__":
    main()
