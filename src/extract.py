def leer_query(ruta_query: str) ->  str:
    with open(ruta_query, 'r', encoding='utf-8') as archivo:
        return  archivo.read()

