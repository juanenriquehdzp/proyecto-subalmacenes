import pandas as pd
import re

def limpiar_articulos(df: pd.DataFrame) ->  pd.Series:
    return(
        df['ARTICULO']
        .astype(str)
        .str.strip()
        .str.upper()
    )

def copiar_df(df: pd.DataFrame) ->  pd.DataFrame:
    df  =   df.copy()
    return  df

def aplicar_reglas_negocio(df: pd.DataFrame)  ->  pd.DataFrame:
# Cambiar botas y ropa invierno a ADIC_BOTA y DEV. TRR INVIERNO
    df['ALMACEN_ORG']    =   df['ALMACEN']

    invierno    =   [
        'BLUSA INVIERNO',
        'BLUSAS INVIERNO',
        'CHAMARRA',
        'CHAMARRAS',
        'CONJUNTO INVIERNO',
        'CONJUNTO PANTS',
        'PANTS',
        'SUDADERA',
        'SUDADERAS',
        'SWEATER',
        'SWETERS',
        'TALLA EXTRA INV',
        'TOPS MESA INVIERNO',
        'VESTIDOS INVIERNO'
    ]
    patron_inv  =   '|'.join(invierno)

    df.loc[
    (df['AGRUP_RUBRO'] == 'CALZADO') &
    (df['NOM_DEPTO'].str.contains('BOT', case=False, na=False)) &
    (df['ALMACEN'].isin(['CEDIS GOM2', 'CEDIS_OUTLET']))
    ,'ALMACEN'] =   'ADIC_BOTA'

    df.loc[
    (df['AGRUP_RUBRO'] == 'ROPA') &
    (df['NOM_DEPTO'].str.contains(patron_inv, case=False, na=False)) &
    (df['ALMACEN']  ==  'DEV. TRR')
    ,'ALMACEN'] =   'DEV. TRR INVIERNO'

    df.loc[
    (df['AGRUP_RUBRO']   ==  'MOTOS') &
    (df['NOM_DEPTO']    ==  'ACCESORIOS'),
    'AGRUP_RUBRO']    =  'MOTOS_ACCESORIOS'

    saldos_calzados_deptos  =   [
    'SUPERREMATE',
    'PARES UNICOS'

    ]

    saldos_saldos_marcas    =   [
    'BOTADERO',
    'BACK IN BLACK',
    'S.AMARILLA',
    'TIANGUIS',
    'BLASITO',
    'OFERTAS P.U.'
    ]

    saldos_deptos_acc   =   [
    'ACCESORIOS','ARTICULOS CANJE'
    ]

    saldos_deptos_ropa  =   [
    'ROPA','ROPA TOTAL'
    ]

    patron_saldos_calzado   =   '|'.join(saldos_calzados_deptos)
    patron_saldos_saldos_marcas =   '|'.join(saldos_saldos_marcas)
    patron_saldos_acc   =   '|'.join(saldos_deptos_acc)
    patron_saldos_deptos_ropa   =   '|'.join(saldos_deptos_ropa)

    df.loc[
        (df['AGRUP_RUBRO']   ==  'SALDOS')   &
        (df['NOM_DEPTO'].str.contains(patron_saldos_calzado, case=False, na=False))  |
        ((df['NOM_DEPTO']    ==  'SALDOS')   &   (df['MARCA'].str.contains(patron_saldos_saldos_marcas, case=False, na=False))) |
        ((df['AGRUP_RUBRO']  ==  'SALDOS') &   (df['MARCA'].str.contains('VM', case=False, na=False))),
        'AGRUP_RUBRO'  
    ] =   'SALDOS_CALZADO'

    df.loc[
        (df['AGRUP_RUBRO']   ==  'SALDOS')   &
        (df['NOM_DEPTO'].str.contains(patron_saldos_acc, case=False, na=False)),
        'AGRUP_RUBRO'
        ]   =   'SALDOS_ACCESORIOS_CANJE'


    df.loc[
        (df['AGRUP_RUBRO']   ==  'SALDOS')   &
        (df['NOM_DEPTO'].str.contains(patron_saldos_deptos_ropa, case=False, na=False))  |
        ((df['NOM_DEPTO'] ==  'SALDOS')    &   (df['MARCA']  ==  'REPTIL')),
        'AGRUP_RUBRO'
        ]   =   'SALDOS_ROPA'


# Totalizar costos y precios
    df['TOTAL_COSTO']    =   df['EXISTENCIA'] *   df['COSTO_IVA_UNIT']
    df['TOTAL_PRECIO']   =   df['EXISTENCIA'] *   df['PRECIO1']


    return  df

# insights del inventario
# def insights(df: pd.DataFrame)  ->  pd.pivot_table:
#     resumen_inventario    =   df.pivot_table(
#     index=  'ALMACEN',
#     columns=    'CEDIS',
#     values= ['EXISTENCIA','TOTAL_COSTO','TOTAL_PRECIO'],
#     aggfunc=    'sum',
#     fill_value= 0
# )


