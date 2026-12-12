from flask import Blueprint, render_template, request, redirect, url_for, flash
from datetime import datetime
from extensions import db
from models import Equipo, Ubicacion

equipos_bp = Blueprint("equipos", __name__)

@equipos_bp.route("/")
def listar():
    q = request.args.get("q", "").strip()
    consulta = Equipo.query
    if q:
        consulta = consulta.filter(db.or_(Equipo.codigo.ilike(f"%{q}%"), Equipo.nombre.ilike(f"%{q}%"), Equipo.marca.ilike(f"%{q}%")))
    equipos = consulta.order_by(Equipo.codigo).all()
    return render_template("equipos.html", equipos=equipos, q=q)

@equipos_bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    ubicaciones = Ubicacion.query.order_by(Ubicacion.nombre).all()
    if request.method == "POST":
        try:
            equipo = Equipo(
                codigo=request.form["codigo"].strip(),
                nombre=request.form["nombre"].strip(),
                tipo=request.form["tipo"].strip(),
                marca=request.form["marca"].strip(),
                modelo=request.form["modelo"].strip(),
                ubicacion_id=int(request.form["ubicacion_id"]),
                estado=request.form["estado"],
                fecha_adquisicion=datetime.strptime(request.form["fecha_adquisicion"], "%Y-%m-%d").date() if request.form.get("fecha_adquisicion") else None,
                garantia_hasta=datetime.strptime(request.form["garantia_hasta"], "%Y-%m-%d").date() if request.form.get("garantia_hasta") else None
            )
            db.session.add(equipo)
            db.session.commit()
            flash("Equipo registrado correctamente.", "success")
            return redirect(url_for("equipos.listar"))
        except Exception as exc:
            db.session.rollback()
            flash("No fue posible registrar el equipo. Verifica los datos y que el código no esté repetido.", "error")
    return render_template("equipo_form.html", equipo=None, ubicaciones=ubicaciones)

@equipos_bp.route("/<int:equipo_id>/editar", methods=["GET", "POST"])
def editar(equipo_id):
    equipo = Equipo.query.get_or_404(equipo_id)
    ubicaciones = Ubicacion.query.order_by(Ubicacion.nombre).all()
    if request.method == "POST":
        try:
            equipo.codigo = request.form["codigo"].strip()
            equipo.nombre = request.form["nombre"].strip()
            equipo.tipo = request.form["tipo"].strip()
            equipo.marca = request.form["marca"].strip()
            equipo.modelo = request.form["modelo"].strip()
            equipo.ubicacion_id = int(request.form["ubicacion_id"])
            equipo.estado = request.form["estado"]
            equipo.fecha_adquisicion = datetime.strptime(request.form["fecha_adquisicion"], "%Y-%m-%d").date() if request.form.get("fecha_adquisicion") else None
            equipo.garantia_hasta = datetime.strptime(request.form["garantia_hasta"], "%Y-%m-%d").date() if request.form.get("garantia_hasta") else None
            db.session.commit()
            flash("Equipo actualizado correctamente.", "success")
            return redirect(url_for("equipos.listar"))
        except Exception:
            db.session.rollback()
            flash("No fue posible actualizar el equipo. Revisa los datos.", "error")
    return render_template("equipo_form.html", equipo=equipo, ubicaciones=ubicaciones)

@equipos_bp.route("/<int:equipo_id>")
def detalle(equipo_id):
    equipo = Equipo.query.get_or_404(equipo_id)
    historial = sorted(equipo.mantenimientos, key=lambda m: m.fecha, reverse=True)
    return render_template("equipo_detalle.html", equipo=equipo, historial=historial)

@equipos_bp.route("/<int:equipo_id>/eliminar", methods=["POST"])
def eliminar(equipo_id):
    equipo = Equipo.query.get_or_404(equipo_id)
    db.session.delete(equipo)
    db.session.commit()
    flash("Equipo eliminado.", "success")
    return redirect(url_for("equipos.listar"))
