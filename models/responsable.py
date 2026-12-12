from extensions import db

class Responsable(db.Model):
    __tablename__ = "responsables"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    correo = db.Column(db.String(150), unique=True, nullable=False)
    mantenimientos = db.relationship("Mantenimiento", back_populates="responsable")
