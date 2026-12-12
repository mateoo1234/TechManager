from datetime import date, timedelta
from models import Mantenimiento, Equipo

class AlertaService:
    @staticmethod
    def obtener_alertas(dias=7):
        hoy = date.today()
        limite = hoy + timedelta(days=dias)
        programados = Mantenimiento.query.filter(
            Mantenimiento.estado == "Programado",
            Mantenimiento.fecha >= hoy,
            Mantenimiento.fecha <= limite
        ).order_by(Mantenimiento.fecha.asc()).all()
        vencidos = Mantenimiento.query.filter(
            Mantenimiento.estado == "Programado",
            Mantenimiento.fecha < hoy
        ).order_by(Mantenimiento.fecha.asc()).all()
        garantias = Equipo.query.filter(
            Equipo.garantia_hasta.isnot(None),
            Equipo.garantia_hasta >= hoy,
            Equipo.garantia_hasta <= limite
        ).all()
        return {"proximos": programados, "vencidos": vencidos, "garantias": garantias}
