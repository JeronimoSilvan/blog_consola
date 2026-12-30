from blog.datos import posts
from blog.menu import mostrar_menu
from blog.operaciones import listar_posts, buscar_por_titulo, filtrar_por_tag
from blog.validaciones import validar_post, obtener_posts_validos


if __name__ == "__main__":
    posts_validos = obtener_posts_validos(posts)

    while True:
        opcion = mostrar_menu()

        if opcion == 1:
            listar_posts(posts_validos)
            descartados = len(posts) - len(posts_validos)
            if descartados > 0:
                print(f"({descartados} post(s) con errores no se muestran. "
                      "Usá la opción 4 para ver el detalle)")

        elif opcion == 2:
            termino = input("Buscar por titulo: ").strip()
            if termino == "":
                print("El término de búsqueda no puede estar vacío.")
            else:
                buscar_por_titulo(posts_validos, termino)

        elif opcion == 3:
            tag = input("Filtrar por tag: ").strip()
            if tag == "":
                print("El tag no puede estar vacío.")
            else:
                filtrar_por_tag(posts_validos, tag)

        elif opcion == 4:
            for numero, post in enumerate(posts, start=1):
                es_valido, mensaje = validar_post(post)
                if es_valido:
                    print(f"Post {numero}: válido")
                else:
                    print(f"Post {numero}: error - {mensaje}")

        elif opcion == 5:
            print("Gracias por usar el sistema del blog. ¡Hasta luego!")
            break

        else:
            print("Opción inválida, intenta de nuevo")
