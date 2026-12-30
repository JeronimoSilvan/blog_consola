from blog.datos import estados_post


def validar_post(post):
    if not isinstance(post, dict):
        return False, "el post no es un diccionario"

    claves_obligatorias = ("id", "titulo", "contenido", "autor", "tags", "estado")
    for clave in claves_obligatorias:
        if clave not in post:
            return False, f'falta la clave "{clave}"'

    if not isinstance(post["titulo"], str) or post["titulo"].strip() == "":
        return False, "el título está vacío o no es texto"
    if not isinstance(post["contenido"], str) or post["contenido"].strip() == "":
        return False, "el contenido está vacío o no es texto"

    if not isinstance(post["autor"], dict):
        return False, "el autor no es un diccionario"
    if "nombre" not in post["autor"]:
        return False, 'el autor no tiene la clave "nombre"'

    if not isinstance(post["tags"], list):
        return False, "los tags no son una lista"

    if post["estado"] not in estados_post:
        return False, f'el estado "{post["estado"]}" no es válido'

    return True, ""


def obtener_posts_validos(lista):
    validos = []
    for post in lista:
        es_valido, _ = validar_post(post)
        if es_valido:
            validos.append(post)
    return validos
