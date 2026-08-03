import pandas as pd
import openpyxl
from    src.config  import  get_engine
from    src.extract import  leer_query
from    src.transform   import  limpiar_articulos, copiar_df, aplicar_reglas_negocio
from    src.save    import  guardar_excel



def main():
    print('Cargando datos de existencias...')
# Cargar las existencias de todos los almacenes
# Devleon
    engine  =   get_engine('leon_viscoi')
    query    =   leer_query('queries/existencias_dev_leon.sql')
    devleon =   pd.read_sql(query,engine)
    devleon['ARTICULO'] =   devleon['ARTICULO'].astype('str')
# Vta empleados
    engine  =   get_engine('vta_empleado_viscoi')
    query   =   leer_query('queries/existencias_vta_empleado.sql')
    vtaempleado =   pd.read_sql(query, engine)
    vtaempleado['ARTICULO'] =   vtaempleado['ARTICULO'].astype('str')
# Gómez
    engine  =   get_engine('gomez_viscoi')
    query   =   leer_query('queries/existencias_gom.sql')
    gomez   =   pd.read_sql(query, engine)
    gomez['ARTICULO'] =   gomez['ARTICULO'].astype('str')
# Leon
    engine  =   get_engine('leon_viscoi')
    query   =   leer_query('queries/bodega_leon.sql')
    leon    =   pd.read_sql(query, engine)
    leon['ARTICULO'] =   leon['ARTICULO'].astype('str')

# Cargar los articulos en un Series para tarer el detalle de los articulos
    articulos   =   pd.concat(
    [
        limpiar_articulos(leon),
        limpiar_articulos(gomez),
        limpiar_articulos(devleon),
        limpiar_articulos(vtaempleado)
    ],
    ignore_index    =   True
    )

    articulos   =   (articulos
    .dropna()
    .loc[lambda x: x.ne('')]
    .loc[lambda x: x.ne('NAN')]
    .drop_duplicates()
    )
    lista_articulo  =   articulos.to_list()

    
    def partir_lista(lista, tam_bloque):
        for i in range(0, len(lista), tam_bloque):
            yield   lista[i:i + tam_bloque]

    resultados  =   []

    for bloque in partir_lista(lista_articulo, tam_bloque=1000):
        lista_sql = ",".join("'" + art.replace("'", "''") + "'" for art in bloque)

        query_base = leer_query("queries/get_articulos_corpo.sql")

        query   =   query_base.format(lista_sql=lista_sql)
        df_bloque   =   pd.read_sql(query, engine)

        resultados.append(df_bloque)
    
    resultados_arts =   pd.concat(resultados, ignore_index=True).drop_duplicates()

    resultados_arts['ARTICULO'] =   resultados_arts['ARTICULO'].astype('str')

    df_master   =   pd.concat(
    [
    copiar_df(leon),
    copiar_df(gomez),
    copiar_df(devleon),
    copiar_df(vtaempleado)
    ], ignore_index=True
    )


    df_master   =   df_master.merge(
    resultados_arts,
    how=    'inner',
    on= 'ARTICULO',
    )

    df_master   =   aplicar_reglas_negocio(df_master)

# Elaborrar resumen


    guardar_excel(df_master, 'master_subalmacen.xlsx')

    print('Master subalmacenes importado correctamente...')


if __name__ ==  '__main__':
    main()