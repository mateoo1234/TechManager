# TechManager

Aplicación web para administrar equipos tecnológicos y realizar seguimiento a sus mantenimientos preventivos y correctivos.

## Tecnologías
- Python 3
- Flask
- Flask-SQLAlchemy
- SQLite
- HTML, CSS y JavaScript

## Requisitos
Python 3.10 o superior recomendado.

## Instalación

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

Linux/macOS:
```bash
source .venv/bin/activate
```

Instalar dependencias:
```bash
pip install -r requirements.txt
```

Ejecutar:
```bash
python app.py
```

Abrir en el navegador:
http://127.0.0.1:5000/dashboard

La primera ejecución crea la base SQLite y carga datos de demostración si no existen equipos registrados.

## Módulos
- Dashboard con indicadores y alertas.
- Gestión, registro, edición y consulta de equipos.
- Registro y consulta de mantenimientos.
- Historial por equipo.
- Alertas de mantenimientos vencidos, próximos y garantías próximas a vencer.

## Consideraciones
Esta versión es una implementación académica local. No incluye autenticación real ni despliegue productivo. Antes de publicarla en un entorno real se deben configurar credenciales seguras, control de acceso, validaciones adicionales y respaldo de la base de datos.
