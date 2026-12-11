"""Consultar precios en la base de datos (datos estructurados).

Los documentos se buscan por significado, en la base vectorial. Un precio, en
cambio, es un dato exacto que vive en una tabla: se consulta con SQL.

Prueba:  python -m rag.precios "¿Cuánto cuesta la leche?"
"""
import re
import sys
import unicodedata

import psycopg

from config import DATABASE_URL

# La tabla solo se consulta si la pregunta habla de precios o de lo que se vende
PALABRAS_DE_PRECIO = {"precio", "precios", "cuesta", "cuestan", "vale", "valen",
                      "valor", "venden", "vende", "costo", "costos", "cuesto", "costar"}

# Palabras de la pregunta que no nombran un producto
PALABRAS_VACIAS = PALABRAS_DE_PRECIO | {
    "cuanto", "cuanta", "cuantos", "que", "como", "una", "uno", "unos", "unas",
    "los", "las", "del", "con", "por", "para", "hay", "tienen", "tiene",
    "kilo", "libra", "caja", "barra",
}

# translate() quita las tildes en la base, igual que sin_tildes() en la pregunta
CONSULTA = """
    SELECT nombre, precio
    FROM producto
    WHERE translate(lower(nombre || ' ' || categoria), 'áéíóúüñ', 'aeiouun') ~ %s
    ORDER BY nombre
    LIMIT 10
"""


def sin_tildes(texto):
    """'Cuánto cuesta el Café' -> 'cuanto cuesta el cafe'"""
    separado = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in separado if not unicodedata.combining(c))


def palabras_de_producto(pregunta):
    """Devuelve las palabras de la pregunta que pueden nombrar un producto."""
    palabras = re.findall(r"[a-z]+", sin_tildes(pregunta))
    if not PALABRAS_DE_PRECIO.intersection(palabras):
        return []                          # la pregunta no es sobre precios
    candidatas = set()
    for palabra in palabras:
        if palabra in PALABRAS_VACIAS:
            continue
        candidatas.add(palabra)
        if palabra.endswith("s"):          # plural: "bananos" -> "banano"
            candidatas.add(palabra[:-1])
        if palabra.endswith("es"):         # plural: "yogures" -> "yogur"
            candidatas.add(palabra[:-2])
    return sorted(c for c in candidatas if len(c) >= 3)


def buscar_productos(pregunta):
    """Busca en la tabla producto lo que menciona la pregunta."""
    palabras = palabras_de_producto(pregunta)
    if not palabras:
        return []
    if not DATABASE_URL:
        print("AVISO: falta DATABASE_URL en .env; se responde sin precios.")
        return []
    # \m y \M marcan el inicio y el fin de una palabra: "pan" no encuentra "panela"
    patron = r"\m(" + "|".join(palabras) + r")(s|es)?\M"
    try:
        with psycopg.connect(DATABASE_URL, connect_timeout=3) as conexion:
            filas = conexion.execute(CONSULTA, (patron,)).fetchall()  # %s evita inyección SQL
    except psycopg.Error as error:
        print(f"AVISO: no se pudo consultar la base de precios: {error}")
        return []
    return [{"nombre": nombre, "precio": precio} for nombre, precio in filas]


def lista_de_precios(productos):
    """Una línea por producto, con el precio en formato colombiano: $3.800"""
    lineas = []
    for p in productos:
        precio = f"{p['precio']:,.0f}".replace(",", ".")
        lineas.append(f"- {p['nombre']}: ${precio}")
    return "\n".join(lineas)


if __name__ == "__main__":
    pregunta = sys.argv[1] if len(sys.argv) > 1 else "¿Cuánto cuesta la leche?"
    palabras = palabras_de_producto(pregunta)
    productos = buscar_productos(pregunta)
    print(f"\nPregunta: {pregunta}")
    print(f"Palabras buscadas en la tabla: {', '.join(palabras) or 'ninguna'}\n")
    print(lista_de_precios(productos) or "No hay productos en la base para esa pregunta.")
