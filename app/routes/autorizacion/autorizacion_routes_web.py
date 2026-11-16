from datetime import datetime

from flask import Blueprint, render_template, abort, request, redirect, url_for
from flask_login import current_user, login_required
import pytz

# Extensions
from app.api.departamento.departamento_service import Departamento_Service
from app.core.auth.permiso_requerido_decorator import permiso_requerido
from app.extensions.db import db
from app.extensions.messages import FlashMessages
from app.api.autorizacion.autorizacion_service import Autorizacion_Service

autorizacion_web_bp = Blueprint(
    "autorizacion_web",
    __name__
)

@autorizacion_web_bp.route("/parametros_autorizacion_horas_web", methods=["GET", "POST"])
@login_required
@permiso_requerido("autorizacion.ver")
def parametros_autorizacion_horas_web():
    if request.method == "POST":
        data = {
            "idDepartamento": request.form.get("idDepartamento"),
            "from_date": request.form.get("from_date"),
            "to_date": request.form.get("to_date"),
        }

        idDepartamento = int(data["idDepartamento"])
        from_date = data["from_date"]
        to_date = data["to_date"]

        departamentos_usuario = {
            d["idDepartamento"]
            for d in current_user.departamentos
        }

        print(data)
        print(data["idDepartamento"])
        print(current_user.departamentos)

        if (
            idDepartamento not in departamentos_usuario
            and current_user.scope_departamentos_global == 0
        ):
            FlashMessages.flash_error("No tiene permisos para ver ese departamento")
            return redirect(url_for("autorizacion_template.parametros_autorizacion_horas_template"))

    return redirect(url_for(
        "autorizacion_template.autorizacion_horas_template",
        idDepartamento = idDepartamento,
        from_date = from_date,
        to_date = to_date,
    ))

@autorizacion_web_bp.route("/crear_autorizacion_web", methods=["POST"])
@login_required
@permiso_requerido("autorizacion.crear")
def crear_autorizacion_web():
    if request.method == "POST":
        data = {
            "idEmpleado": request.form.get("idEmpleado"),
            "fecha_registro": request.form.get("fecha_registro"),
            "horas_autorizadas": request.form.get("horas_autorizadas"),
            "autorizado_horas_extra": request.form.get("autorizado_horas_extra"),
            "observacion_autorizacion": request.form.get("observacion_autorizacion"),
            "fecha_autorizacion": datetime.now(pytz.timezone("America/Guatemala")),
            "idUsuario_autorizacion": current_user.id
        }

        result = Autorizacion_Service.create_autorizacion_service(db, data)

        if "error" in result:
            FlashMessages.flash_error(result["error"])
            return redirect(url_for("autorizacion_template.listaAutorizaciones_template"))
        else:
            FlashMessages.flash_success("Autorización creada correctamente.")
            return redirect(url_for("autorizacion_template.listaAutorizaciones_template"))

    return redirect(url_for("autorizacion_template.listaAutorizaciones_template"))

@autorizacion_web_bp.route("/editar_autorizacion_web", methods=["GET", "POST"])
@login_required
@permiso_requerido("autorizacion.editar")
def editar_autorizacion_web():
    if request.method == "POST":
        data = {
            "idAutorizacion": request.form.get("idAutorizacion"),
            "fecha_registro": request.form.get("fecha_registro"),
            "horas_autorizadas": request.form.get("horas_autorizadas"),
            "observacion_autorizacion": request.form.get("observacion_autorizacion"),
        }

        result = Autorizacion_Service.update_autorizacion_service(db, data)

        if "error" in result:
            FlashMessages.flash_error(result["error"])
            return redirect(url_for(
                "autorizacion_template.listaAutorizaciones_template", 
            ))
        else:
            FlashMessages.flash_success(result["mensaje"])
            return redirect(url_for(
                "autorizacion_template.listaAutorizaciones_template", 
            ))

    return redirect(url_for(
        "autorizacion_template.listaAutorizaciones_template", 
    ))    

@autorizacion_web_bp.route("/delete_autorizacion_web", methods=["POST"])
@login_required
@permiso_requerido("autorizacion.eliminar")
def delete_autorizacion_web():
    if request.method == "POST":
        data = {
            "idAutorizacion": request.form.get("idAutorizacion"),
        }

        result = Autorizacion_Service.delete_autorizacion_service(db, data)

        if "error" in result:
            FlashMessages.flash_error(result["error"])
            return redirect(url_for(
                "autorizacion_template.listaAutorizaciones_template",
            ))
        else:
            FlashMessages.flash_success(result["mensaje"])
            return redirect(url_for(
                "autorizacion_template.listaAutorizaciones_template",
            ))

    return redirect(url_for(
        "autorizacion_template.listaAutorizaciones_template", 
    ))