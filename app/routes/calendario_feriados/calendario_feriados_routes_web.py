from flask import Blueprint, render_template, abort, request, redirect, url_for
from flask_login import login_required

from app.api.calendario_feriados.calendario_feriados_service import Feriado_Service

# Extensions
from app.core.auth.permiso_requerido_decorator import permiso_requerido
from app.extensions.db import db
from app.extensions.messages import FlashMessages

feriado_web_bp = Blueprint(
    "feriado_web",
    __name__
)

@feriado_web_bp.route("/crear_feriado_web", methods=["POST"])
@login_required
@permiso_requerido("feriado.crear")
def crear_feriado_web():
    if request.method == "POST":
        data = {
            "fecha_feriado": request.form.get("fecha_feriado"),
            "nombre_feriado": request.form.get("nombre_feriado"),
            "tipo_feriado": request.form.get("tipo_feriado"),
            "es_medio_dia": 1 if request.form.get("es_medio_dia") == 1 else 0
        }

        result = Feriado_Service.createFeriado_service(db, data)

        if "error" in result:
            FlashMessages.flash_error(result["error"])
            return redirect(url_for("feriado_template.listaFeriados_template"))
        else:
            FlashMessages.flash_success(result["mensaje"])
            return redirect(url_for("feriado_template.listaFeriados_template"))

    return redirect(url_for("feriado_template.listaFeriados_template",))

@feriado_web_bp.route("/eliminar_feriado_web", methods=["POST"])
@login_required
@permiso_requerido("feriado.eliminar")
def eliminar_feriado_web():
    if request.method == "POST":
        data = {
            "idFeriado": request.form.get("idFeriado"),
        }

        result = Feriado_Service.deleteFeriado_service(db, data)

        if "error" in result:
            FlashMessages.flash_error(result["error"])
            return redirect(url_for("feriado_template.listaFeriados_template"))
        else:
            FlashMessages.flash_success(result["mensaje"])
            return redirect(url_for("feriado_template.listaFeriados_template"))

    return redirect(url_for("feriado_template.listaFeriados_template",))
