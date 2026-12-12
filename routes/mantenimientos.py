from flask import Blueprint, render_template, request, redirect, url_for, flash
from datetime import datetime
from extensions import db
from models import Equipo, Mantenimiento, Responsable

mantenimientos_bp = Blueprint("mantenimientos", __name__)

@mantenimientos_bp.route("/")
def listar():
    mantenimientos = Mantenimiento.query.order_by(Mantenimiento.fecha.desc()).all()
    return render_template("mantenimientos.html", mantenimientos=mantenimientos)

@mantenimientos_bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    equipos = Equipo.query.order_by(Equipo.nombre).all()
    responsables = Responsable.query.order_by(Responsable.nombre).all()
    if request.method == "POST":
        try:
            equipo = Equipo.query.get_or_404(int(request.form["equipo_id"]))
            fecha = datetime.strptime(request.form["fecha"], "%Y-%m-%d").date()
            estado = request.form["estado"]
            mantenimiento = Mantenimiento(
                equipo_id=equipo.id,
                tipo=request.form["tipo"],
                fecha=fecha,
                descripcion=request.form["descripcion"].strip(),
                responsable_id=int(request.form["responsable_id"]),
                observaciones=request.form.get("observaciones", "").strip(),
                estado_resultante=request.form["estado_resultante"],
                estado=estado
            )
            db.session.add(mantenimiento)
            if estado == "Completado":
                equipo.actualizar_estado(request.form["estado_resultante"])
            elif estado == "En proceso":
                equipo.actualizar_estado("En mantenimiento")
            db.session.commit()
            flash("Mantenimiento registrado correctamente.", "success")
            return redirect(url_for("mantenimientos.listar"))
        except Exception:
            db.session.rollback()
            flash("No fue posible registrar el mantenimiento. Verifica los campos.", "error")
    return render_template("mantenimiento_form.html", equipos=equipos, responsables=responsables)

@mantenimientos_bp.route("/<int:mantenimiento_id>/completar", methods=["POST"])
def completar(mantenimiento_id):
    mantenimiento = Mantenimiento.query.get_or_404(mantenimiento_id)
    mantenimiento.estado = "Completado"
    mantenimiento.equipo.actualizar_estado(mantenimiento.estado_resultante)
    db.session.commit()
    flash("Mantenimiento marcado como completado.", "success")
    return redirect(request.referrer or url_for("mantenimientos.listar"))

@mantenimientos_bp.route("/<int:mantenimiento_id>/historial")
def historial(mantenimiento_id):
    mantenimiento = Mantenimiento.query.get_or_404(mantenimiento_id)
    return redirect(url_for("equipos.detalle", equipo_id=mantenimiento.equipo_id))
