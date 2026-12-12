from flask import Blueprint, render_template
from datetime import date, timedelta
from models import Equipo, Mantenimiento
from services.alerta_service import AlertaService

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/dashboard")
def dashboard():
    total = Equipo.query.count()
    operativos = Equipo.query.filter_by(estado="Operativo").count()
    en_mantenimiento = Equipo.query.filter_by(estado="En mantenimiento").count()
    alertas = AlertaService.obtener_alertas()
    recientes = Mantenimiento.query.order_by(Mantenimiento.fecha.desc()).limit(6).all()
    proximos_7 = len(alertas["proximos"])
    return render_template("dashboard.html", total=total, operativos=operativos,
        en_mantenimiento=en_mantenimiento, proximos=proximos_7,
        recientes=recientes, alertas=alertas)
