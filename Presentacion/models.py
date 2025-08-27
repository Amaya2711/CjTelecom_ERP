



from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
db = SQLAlchemy()

# Modelo para la tabla Ubigeo
class Ubigeo(db.Model):
    __tablename__ = 'ubigeo'
    CodUbigeo = db.Column(db.String(6), primary_key=True)
    NombreUbigeo = db.Column(db.String(200))

# Modelo para la vista vErp_Ubigeo (solo lectura)
class vErp_Ubigeo(db.Model):
    __tablename__ = 'vErp_Ubigeo'
    CodUbigeo = db.Column(db.String(6), primary_key=True)
    NombreUbigeo = db.Column(db.String(200))

from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
db = SQLAlchemy()

# Modelo para la vista vMulta (solo lectura)
class vMulta(db.Model):
    __tablename__ = 'vMulta'
    IdMulta = db.Column(db.Numeric, primary_key=True)
    CodUbigeo = db.Column(db.String(6))
    NombreUbigeo = db.Column(db.String(200))
    IdLugar = db.Column(db.Integer)
    Lugar = db.Column(db.String(50))
    FecEmision = db.Column(db.DateTime)
    FecRecepcion = db.Column(db.DateTime)
    IdTipDoc = db.Column(db.Integer)
    Tipo_Documento = db.Column(db.String(50))
    Referencia = db.Column(db.String(250))
    IdCriticidad = db.Column(db.Integer)
    Criticidad = db.Column(db.String(50))
    IdDirigido = db.Column(db.Integer)
    Empleado = db.Column(db.String(250))
    IdCliente = db.Column(db.Integer)
    Cliente = db.Column(db.String(50))
    IdMedio = db.Column(db.Integer)
    Medio = db.Column(db.String(50))
    Motivo = db.Column(db.String(250))
    IdRecibido = db.Column(db.Integer)
    Recibido = db.Column(db.String(250))
    Observacion = db.Column(db.String(250))
    FechaCreacion = db.Column(db.DateTime)
    UsuarioCreacion = db.Column(db.String(11))
    Imagen = db.Column(db.String(50))
    MontoMulta = db.Column(db.Numeric)
    IdMoneda = db.Column(db.Integer)
    Moneda = db.Column(db.String(50))
    IdSolicitado = db.Column(db.Integer)
    IdAtendido = db.Column(db.Integer)
    Fecha_Cliente = db.Column(db.DateTime)
    FechaObj_Cliente = db.Column(db.DateTime)
    IdGerencia = db.Column(db.Integer)
    IdDireccion = db.Column(db.Integer)
    IdContrata = db.Column(db.Integer)
    IdResponsable = db.Column(db.Integer)
    IdEstado = db.Column(db.Integer)
    TxtInfraccion = db.Column(db.String(1000))
    TxtMedida = db.Column(db.String(1000))
    TxtAfectacion = db.Column(db.String(1000))
    TxtConcepto = db.Column(db.String(1000))
    TxtLugar = db.Column(db.String(1000))
    Usuario = db.Column(db.String(20))
    FecCreaDet = db.Column(db.Date)
    Solicitante_Cliente = db.Column(db.String(250))
    Atendido_Cliente = db.Column(db.String(250))
    Responsable = db.Column(db.String(250))
    Contrata = db.Column(db.String(250))

class Usuario(UserMixin, db.Model):
    __tablename__ = 'USUARIO'
    IdUsuario = db.Column(db.String(50), primary_key=True)
    Clave = db.Column(db.String(255), nullable=False)
    IdEstado = db.Column(db.Integer, nullable=False)
    # Agrega otros campos según la estructura de la tabla USUARIO

    def get_id(self):
        return self.IdUsuario



# Modelo para la vista vErp_LugarLegal (solo lectura)
class vErp_LugarLegal(db.Model):
    __tablename__ = 'vErp_LugarLegal'
    IdLugar = db.Column(db.Integer, primary_key=True)
    Lugar = db.Column(db.String(100))



