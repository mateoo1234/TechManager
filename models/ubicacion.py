from extensions import db

class Ubicacion(db.Model):
    __tablename__ = "ubicaciones"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.String(200), default="")
    equipos = db.relationship("Equipo", back_populates="ubicacion")
