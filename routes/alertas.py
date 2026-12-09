from flask import Blueprint, render_template
from services.alerta_service import AlertaService
from models import Mantenimiento

alertas_bp = Blueprint("alertas", __name__)

@alertas_bp.route("/")
def listar():
    alertas = AlertaService.obtener_alertas(dias=30)
    return render_template("alertas.html", alertas=alertas)
