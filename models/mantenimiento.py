from extensions import db

class Mantenimiento(db.Model):
    __tablename__ = "mantenimientos"
    id = db.Column(db.Integer, primary_key=True)
    equipo_id = db.Column(db.Integer, db.ForeignKey("equipos.id"), nullable=False)
    tipo = db.Column(db.String(30), nullable=False)
    fecha = db.Column(db.Date, nullable=False)
    descripcion = db.Column(db.Text, nullable=False)
    responsable_id = db.Column(db.Integer, db.ForeignKey("responsables.id"), nullable=False)
    observaciones = db.Column(db.Text, default="")
    estado_resultante = db.Column(db.String(40), nullable=False)
    estado = db.Column(db.String(30), nullable=False, default="Programado")
    equipo = db.relationship("Equipo", back_populates="mantenimientos")
    responsable = db.relationship("Responsable", back_populates="mantenimientos")
