def guardar_excel(df, nombre_archivo, carpeta='output'):
    import os

    os.makedirs(carpeta, exist_ok=True)
    ruta    =   os.path.join(carpeta, nombre_archivo)

    df.to_excel(ruta, index=False)