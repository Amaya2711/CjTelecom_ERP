import getpass
from sqlalchemy import create_engine, MetaData, Table, select

# Cadena de conexión para SQL Server usando pyodbc
db_url = (
    'mssql+pyodbc://SA:AuT1iQS6Gxp9ysX@161.132.37.248/JC_Db?'
    'driver=ODBC+Driver+17+for+SQL+Server&'
    'Persist Security Info=True&Pooling=False&MultipleActiveResultSets=False&Encrypt=no&TrustServerCertificate=no'
)

def login():
    engine = create_engine(db_url)
    metadata = MetaData()
    usuario_table = Table('USUARIO', metadata, autoload_with=engine)

    user = input('IDUSUARIO: ')
    password = getpass.getpass('CLAVE: ')

    stmt = select(usuario_table).where(
        usuario_table.c.IDUSUARIO == user,
        usuario_table.c.CLAVE == password,
        usuario_table.c.IDESTADO == 1
    )
    with engine.connect() as conn:
        result = conn.execute(stmt).fetchone()
        if result:
            print('Acceso permitido.')
        else:
            print('Acceso denegado.')

if __name__ == "__main__":
    login()
