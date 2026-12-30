# Blog por consola

Sistema de blog por consola hecho en Python. Permite ver los posts, buscar por título, filtrar por tag y validar la estructura de los posts desde un menú interactivo.

## Cómo ejecutarlo

Desde la carpeta raíz del proyecto (donde está `main.py`):

```
python main.py
```

El archivo que se ejecuta es **`main.py`**. No hace falta instalar nada, solo tener Python 3.

## Menú

1. **Ver todos los posts**: muestra título, autor y estado de cada post válido.
2. **Buscar por titulo**: pide un término y muestra los posts cuyo título lo contenga (sin distinguir mayúsculas de minúsculas).
3. **Filtrar por tag**: pide un tag y muestra los posts que lo tengan (sin distinguir mayúsculas de minúsculas).
4. **Validar posts**: revisa todos los posts e indica cuáles son válidos y cuáles tienen errores.
5. **Salir**: muestra un mensaje de despedida y termina el programa.

## Organización del proyecto

```
blog_consola/
│
├── main.py
├── README.md
│
└── blog/
    ├── __init__.py
    ├── datos.py
    ├── menu.py
    ├── operaciones.py
    └── validaciones.py
```

| Archivo | Responsabilidad |
|---|---|
| `main.py` | Archivo principal. Importa las piezas del paquete `blog` y coordina el menú llamando a la función de cada opción. |
| `blog/__init__.py` | Permite que Python reconozca la carpeta `blog` como un paquete. |
| `blog/datos.py` | Datos base: `perfil_autor`, `estados_post`, `etiquetas_blog` y `posts`. |
| `blog/menu.py` | Muestra el menú y captura la opción del usuario con `input()`. |
| `blog/operaciones.py` | Funciones del blog: `listar_posts`, `buscar_por_titulo` y `filtrar_por_tag`. |
| `blog/validaciones.py` | Reglas de validación: `validar_post` y `obtener_posts_validos`. |
