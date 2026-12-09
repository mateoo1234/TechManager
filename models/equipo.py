from extensions import db

class Equipo(db.Model):
    __tablename__ = "equipos"
    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(30), unique=True, nullable=False)
    nombre = db.Column(db.String(120), nullable=False)
    tipo = db.Column(db.String(60), nullable=False)
    marca = db.Column(db.String(80), nullable=False)
    modelo = db.Column(db.String(100), nullable=False)
    ubicacion_id = db.Column(db.Integer, db.ForeignKey("ubicaciones.id"), nullable=False)
    estado = db.Column(db.String(40), nullable=False, default="Operativo")
    fecha_adquisicion = db.Column(db.Date, nullable=True)
    garantia_hasta = db.Column(db.Date, nullable=True)
    ubicacion = db.relationship("Ubicacion", back_populates="equipos")
    mantenimientos = db.relationship("Mantenimiento", back_populates="equipo", cascade="all, delete-orphan")

    def actualizar_estado(self, nuevo_estado):
        self.estado = nuevo_estado

    def __repr__(self):
        return f"<Equipo {self.codigo}: {self.nombre}>"
