from flask import Blueprint, render_template, abort, request, redirect, url_for
from flask_login import login_required

# Extensions
from app.api.departamento.departamento_service import Departamento_Service
from app.core.auth.permiso_requerido_decorator import permiso_requerido
from app.extensions.db import db
from app.extensions.messages import FlashMessages
from app.api.configuracion.configuracion_service import Configuracion_Service

configuracion_web_bp = Blueprint(
    "configuracion_web",
    __name__
)

@configuracion_web_bp.route("/crear_configuracion_web", methods=["POST"])
@login_required
@permiso_requerido("configuracion.crear")
def crear_configuracion_web():
    if request.method == "POST":
        data = {
            "categoria_configuracion": request.form.get("categoria_configuracion"),
            "clave_configuracion": request.form.get("clave_configuracion"),
            "valor": request.form.get("valor_configuracion"),
            "tipo_configuracion": request.form.get("tipo_configuracion"),
            "descripcion_configuracion": request.form.get("descripcion_configuracion")
        }

        if data["tipo_configuracion"] == "BOOL":
            data["valor_configuracion"] = 0 if data["valor"] is None else 1
        elif  data["tipo_configuracion"] == "STRING":
            data["valor_configuracion"] = str(data["valor"]) 
        else:
            data["valor_configuracion"] = int(data["valor"]) 

        result = Configuracion_Service.createConfiguracion_service(db, data)

        if "error" in result:
            FlashMessages.flash_error(result["error"])
            return redirect(url_for("configuracion_template.listaConfiguraciones_template"))
        else:
            FlashMessages.flash_success(result["mensaje"])
            return redirect(url_for("configuracion_template.listaConfiguraciones_template"))

    return redirect(url_for("configuracion_template.listaConfiguraciones_template"))

@configuracion_web_bp.route("/editar_configuracion_web", methods=["POST"])
@login_required
@permiso_requerido("configuracion.editar")
def editar_configuracion_web():
    if request.method == "POST":
        data = {
            "idConfiguracion": request.form.get("idConfiguracion"),
            "categoria_configuracion": request.form.get("categoria_configuracion"),
            "clave_configuracion": request.form.get("clave_configuracion"),
            "valor": request.form.get("valor_configuracion"),
            "tipo_configuracion": request.form.get("tipo_configuracion"),
            "descripcion_configuracion": request.form.get("descripcion_configuracion")
        }

        if data["tipo_configuracion"] == "BOOL":
            data["valor_configuracion"] = 0 if data["valor"] is None else 1
        elif  data["tipo_configuracion"] == "STRING":
            data["valor_configuracion"] = str(data["valor"]) 
        else:
            data["valor_configuracion"] = int(data["valor"]) 

        result = Configuracion_Service.updateConfiguracion_service(db, data)

        if "error" in result:
            FlashMessages.flash_error(result["error"])
            return redirect(url_for("configuracion_template.listaConfiguraciones_template"            ))
        else:
            FlashMessages.flash_success(result["mensaje"])
            return redirect(url_for("configuracion_template.listaConfiguraciones_template"            ))

    return redirect(url_for("configuracion_template.listaConfiguraciones_template"))    

@configuracion_web_bp.route("/eliminar_configuracion_web", methods=["POST"])
@login_required
@permiso_requerido("configuracion.eliminar")
def eliminar_configuracion_web():
    if request.method == "POST":
        data = {
            "idConfiguracion": request.form.get("idConfiguracion"),
        }

        result =Configuracion_Service.deleteConfiguracion_service(db, data)

        if "error" in result:
            FlashMessages.flash_error(result["error"])
            return redirect(url_for("configuracion_template.listaConfiguraciones_template"))
        else:
            FlashMessages.flash_success(result["mensaje"])
            return redirect(url_for("configuracion_template.listaConfiguraciones_template"))

    return redirect(url_for("configuracion_template.listaConfiguraciones_template"))    