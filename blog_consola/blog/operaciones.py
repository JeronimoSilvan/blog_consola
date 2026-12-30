def listar_posts(lista):
    if len(lista) == 0:
        print("No hay posts para mostrar")
    for post in lista:
        print(f"Titulo: {post['titulo']} - Autor: {post['autor']['nombre']} - Estado: {post['estado']}")


def buscar_por_titulo(lista, termino):
    termino = termino.lower()
    encontrados = 0
    for post in lista:
        titulo = post["titulo"].lower()
        if termino in titulo:
            print(f"Titulo: {post['titulo']} - Autor: {post['autor']['nombre']}")
            encontrados = encontrados + 1
    if encontrados == 0:
        print("No se encontraron post con ese titulo")


def filtrar_por_tag(lista, tag):
    tag = tag.lower()
    encontrados = 0
    for post in lista:
        tags_minusculas = [t.lower() for t in post["tags"]]
        if tag in tags_minusculas:
            print(f"Titulo: {post['titulo']} - Autor: {post['autor']['nombre']}")
            encontrados = encontrados + 1
    if encontrados == 0:
        print("No se encontraron posts con ese tag")
