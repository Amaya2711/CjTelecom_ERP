
from sqlalchemy import create_engine, MetaData
from sqlalchemy.ext.declarative import declarative_base
import os

# Cadena de conexión para SQL Server usando pyodbc
db_url = (
    'mssql+pyodbc://SA:AuT1iQS6Gxp9ysX@161.132.37.248/JC_Db?'
    'driver=ODBC+Driver+17+for+SQL+Server&'
    'Persist Security Info=True&Pooling=False&MultipleActiveResultSets=False&Encrypt=False&TrustServerCertificate=False'
)

Base = declarative_base()

ENTITIES_DIR = 'entities'
os.makedirs(ENTITIES_DIR, exist_ok=True)

def camel_case(s):
    return ''.join(word.capitalize() for word in s.split('_'))

def generate_entities():
    engine = create_engine(db_url)
    metadata = MetaData()
    metadata.reflect(bind=engine)
    for table_name, table in metadata.tables.items():
        class_name = camel_case(table_name)
        code = f"""from sqlalchemy.ext.declarative import declarative_base\nfrom sqlalchemy import Table, MetaData\n\nBase = declarative_base()\n\n{class_name} = type('{class_name}', (Base,), {{'__table__': Table('{table_name}', MetaData(), autoload_with=None)}})\n"""
        with open(os.path.join(ENTITIES_DIR, f"{class_name}.py"), 'w', encoding='utf-8') as f:
            f.write(code)
        print(f"Archivo generado: {ENTITIES_DIR}/{class_name}.py")

if __name__ == "__main__":
    generate_entities()
