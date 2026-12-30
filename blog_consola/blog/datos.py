perfil_autor = {
    "nombre": "Jeronimo SIlvan",
    "bio": "Ingeniero en Inteligencia Artificial.",
    "especialidad": "Python y SQL",
    "redes_sociales": ["@jerosilvan", "@jero_ia"]
}


estados_post = ("borrador", "publicado", "archivado")
etiquetas_blog = {"Python", "SQL", "Web", "IA", "Python", "AI"}


posts = [
    {
        "id": 1,
        "titulo": "Primeros pasos con Python",
        "contenido": "En este post veremos cómo empezar a programar con Python.",
        "autor": perfil_autor,
        "tags": ["Python", "Principiantes"],
        "estado": "publicado"
    },
    {
        "id": 2,
        "titulo": "Como usar la IA",
        "contenido": "Un recorrido por las herramientas de IA más usadas.",
        "autor": perfil_autor,
        "tags": ["Inteligencia Artificial", "ChatGPT", "Web", "Gemini"],
        "estado": "borrador"
    },
    {
        "id": 3,
        "titulo": "Los principios sobre SQL",
        "autor": perfil_autor,
        "tags": ["SQL", "Base de Datos"],
        "estado": "archivado"
    }
]
