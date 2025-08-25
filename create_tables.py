from Presentacion.models import db

def run():
    db.create_all()
    print("Tablas creadas correctamente.")
