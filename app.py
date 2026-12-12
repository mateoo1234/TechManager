from flask import Flask, render_template
from datetime import date, timedelta
from config import Config
from extensions import db
from routes.dashboard import dashboard_bp
from routes.equipos import equipos_bp
from routes.mantenimientos import mantenimientos_bp
from routes.alertas import alertas_bp
from models import Equipo, Mantenimiento, Responsable, Ubicacion

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    app.register_blueprint(dashboard_bp)
    app.register_blueprint(equipos_bp, url_prefix="/equipos")
    app.register_blueprint(mantenimientos_bp, url_prefix="/mantenimientos")
    app.register_blueprint(alertas_bp, url_prefix="/alertas")

    @app.route("/")
    def inicio():
        return render_template("base_redirect.html")

    with app.app_context():
        db.create_all()
        # Datos de demostración: se insertan únicamente cuando la base está vacía.
        if not Equipo.query.first():
            ubicacion = Ubicacion(nombre="Sede principal", descripcion="Piso 2 - Área de tecnología")
            db.session.add(ubicacion)
            db.session.flush()
            responsables = [
                Responsable(nombre="Carlos Méndez", correo="carlos@techmanager.local"),
                Responsable(nombre="Laura Salazar", correo="laura@techmanager.local"),
                Responsable(nombre="Andrés Rojas", correo="andres@techmanager.local"),
                Responsable(nombre="Sofía Ramírez", correo="sofia@techmanager.local"),
            ]
            db.session.add_all(responsables)
            db.session.flush()
            equipos = [
                Equipo(codigo="EQ-003", nombre="Impresora LaserJet", tipo="Impresora", marca="HP", modelo="LaserJet Pro", ubicacion_id=ubicacion.id, estado="Operativo", fecha_adquisicion=date(2024, 2, 10), garantia_hasta=date(2024, 2, 10)),
                Equipo(codigo="EQ-002", nombre="Servidor PowerEdge", tipo="Servidor", marca="Dell", modelo="PowerEdge R550", ubicacion_id=ubicacion.id, estado="Operativo", fecha_adquisicion=date(2024, 2, 10), garantia_hasta=date(2024, 2, 10)),
                Equipo(codigo="EQ-005", nombre="Switch Catalyst", tipo="Red", marca="Cisco", modelo="Catalyst 9200", ubicacion_id=ubicacion.id, estado="En mantenimiento", fecha_adquisicion=date(2024, 2, 10), garantia_hasta=date(2024, 2, 10)),
                Equipo(codigo="EQ-001", nombre='MacBook Pro 14"', tipo="Computador", marca="Apple", modelo="M3 Pro", ubicacion_id=ubicacion.id, estado="Operativo", fecha_adquisicion=date(2024, 2, 10), garantia_hasta=date(2024, 2, 10)),
            ]
            db.session.add_all(equipos)
            db.session.flush()
            
            hoy = date.today()
            mantenimientos = [
                Mantenimiento(equipo_id=equipos[0].id, tipo="Correctivo", fecha=hoy - timedelta(days=1), descripcion="Revisión de atasco y limpieza del sistema de alimentación.", responsable_id=responsables[0].id, observaciones="Prueba de impresión satisfactoria.", estado_resultante="En proceso", estado="En proceso"),
                Mantenimiento(equipo_id=equipos[1].id, tipo="Preventivo", fecha=hoy - timedelta(days=2), descripcion="Limpieza interna y revisión de discos.", responsable_id=responsables[1].id, observaciones="Sin novedades.", estado_resultante="Operativo", estado="Completado"),
                Mantenimiento(equipo_id=equipos[2].id, tipo="Correctivo", fecha=hoy - timedelta(days=3), descripcion="Diagnóstico de puertos de red.", responsable_id=responsables[2].id, observaciones="Pendiente repuesto.", estado_resultante="En mantenimiento", estado="En proceso"),
                Mantenimiento(equipo_id=equipos[3].id, tipo="Preventivo", fecha=hoy - timedelta(days=5), descripcion="Actualización y revisión general.", responsable_id=responsables[3].id, observaciones="Equipo verificado.", estado_resultante="Operativo", estado="Completado"),
                Mantenimiento(equipo_id=equipos[1].id, tipo="Preventivo", fecha=hoy + timedelta(days=2), descripcion="Mantenimiento preventivo programado.", responsable_id=responsables[1].id, observaciones="Actividad programada.", estado_resultante="Operativo", estado="Programado"),
            ]
            db.session.add_all(mantenimientos)
            db.session.commit()
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
