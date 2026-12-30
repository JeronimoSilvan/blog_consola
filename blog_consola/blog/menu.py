def mostrar_menu():
    print("##### MENU DEL BLOG #####")
    print("1. Ver todos los posts")
    print("2. Buscar por titulo")
    print("3. Filtrar por tag")
    print("4. Validar posts")
    print("5. Salir")

    while True:
        texto = input("Elegir opcion: ")
        texto = texto.strip()
        try:
            opcion = int(texto)
            return opcion
        except ValueError:
            print("Error! Escribí un número")
