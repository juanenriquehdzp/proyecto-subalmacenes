import  os
from    sqlalchemy  import  create_engine
from    sqlalchemy  import  URL


CONEXIONES  =   {
    'leon_viscoi':{
        'server': '172.22.1.4',
        'database': 'VISCOI',
        'username': os.getenv('BD_USER_REPORTOFFICE'),
        'password': os.getenv('DB_PASS_REPORTOFFICE'),
        'trusted_connection': False,
        'driver': 'ODBC Driver 17 for SQL Server'
    }
,
    'gomez_viscoi':{
        'server': '172.20.1.4',
        'database': 'VISCOI',
        'username': os.getenv('BD_USER_REPORTOFFICE'),
        'password': os.getenv('DB_PASS_REPORTOFFICE'),
        'trusted_connection': False,
        'driver': 'ODBC Driver 17 for SQL Server'
    }
,
    'vta_empleado_viscoi':{
        'server': '172.20.1.147',
        'database': 'VISCOI',
        'username': os.getenv('BD_USER_VTAEMPL'),
        'password': os.getenv('DB_PASS_VTAEMPL'),
        'trusted_connection': False,
        'driver': 'ODBC Driver 17 for SQL Server'
    }
,
    'corpo_viscoi':{
        'server': '172.16.1.6',
        'database': 'VISCOI',
        'username': os.getenv('BD_USER_CORPO'),
        'password': os.getenv('DB_PASS_CORPO'),
        'trusted_connection': False,
        'driver': 'ODBC Driver 17 for SQL Server'
    }
,
    'usuario_practicas':{
        'server': '.',
        'database': 'CEDIS_ANALYTICS',
        'username': os.getenv('BD_USER_ANALYTICS'),
        'password': os.getenv('DB_PASS_ANALYTICS'),
        'trusted_connection': False,
        'driver': 'ODBC Driver 17 for SQL Server'
    }
}


def get_engine(nombre_conexion:str) ->  str:
    cfg =   CONEXIONES[nombre_conexion]

    if  cfg['trusted_connection']:
        connection_url  =   URL.create(
            "mssql+pyodbc",
            host=cfg["server"],
            database=cfg["database"],
            query={
                "driver": cfg["driver"],
                "trusted_connection": "yes"
            }
    )

    else:

        connection_url = URL.create(
            "mssql+pyodbc",
            username=cfg["username"],
            password=cfg["password"],
            host=cfg["server"],
            database=cfg["database"],
            query={
                "driver": cfg["driver"],
                "TrustServerCertificate": "yes"
            }
        )
    engine  =   create_engine(connection_url)
    return  engine


