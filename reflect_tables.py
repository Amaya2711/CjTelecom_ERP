from sqlalchemy import create_engine, MetaData, Table

# Cadena de conexión para SQL Server usando pyodbc
db_url = (
    'mssql+pyodbc://SA:AuT1iQS6Gxp9ysX@161.132.37.248/JC_Db?'
    'driver=ODBC+Driver+17+for+SQL+Server&'
    'Persist Security Info=True&Pooling=False&MultipleActiveResultSets=False&Encrypt=no&TrustServerCertificate=no'
)

# Crear el engine y reflejar las tablas existentes
def reflect_tables():
    engine = create_engine(db_url)
    metadata = MetaData()
    metadata.reflect(bind=engine)
    for table_name in metadata.tables:
        print(f"Tabla encontrada: {table_name}")
    return metadata

if __name__ == "__main__":
    reflect_tables()
