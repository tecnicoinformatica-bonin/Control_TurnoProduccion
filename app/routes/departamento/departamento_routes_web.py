from flask import Blueprint, render_template, abort, request, redirect, url_for
from flask_login import login_required

# Extensions
from app.core.auth.permiso_requerido_decorator import permiso_requerido
from app.extensions.db import db
from app.extensions.messages import FlashMessages

from app.api.departamento.departamento_service import Departamento_Service

departamento_web_bp = Blueprint(
    "departamento_web",
    __name__
)

@departamento_web_bp.route("/crearDepartamento_web", methods=["GET", "POST"])
@login_required
@permiso_requerido("departamento.crear")
def crearDepartamento_web():
    if request.method == "POST":
        data = {
            "nombre_departamento": request.form.get("nombre_departamento"),
            "aplica_horas_extra": request.form.get("aplica_horas_extra"),
            "dept_color": request.form.get("dept_color"),
        }

        result = Departamento_Service.createDepartamento_service(db, data)

        if "error" in result:
            FlashMessages.flash_error(result["error"])
            return redirect(url_for("departamento_template.listaDepartamentos_template"))
        else:
            FlashMessages.flash_success(result["mensaje"])
            return redirect(url_for("departamento_template.listaDepartamentos_template"))

    return redirect(url_for("departamento_template.listaDepartamentos_template"))    

@departamento_web_bp.route("/editarDepartamento_web", methods=["GET", "POST"])
@login_required
@permiso_requerido("departamento.editar")
def editarDepartamento_web():
    if request.method == "POST":
        data = {
            "idDepartamento": request.form.get("idDepartamento"),
            "nombre_departamento": request.form.get("nombre_departamento"),
            "aplica_horas_extra": request.form.get("aplica_horas_extra"),
            "dept_color": request.form.get("dept_color"),
        }

        result = Departamento_Service.updateDepartamento_service(db, data)

        if "error" in result:
            FlashMessages.flash_error(result["error"])
            return redirect(url_for("departamento_template.listaDepartamentos_template"))
        else:
            FlashMessages.flash_success(result["mensaje"])
            return redirect(url_for("departamento_template.listaDepartamentos_template"))

    return redirect(url_for("departamento_template.listaDepartamentos_template"))

@departamento_web_bp.route("/eliminarDepartamento_web", methods=["GET", "POST"])
@login_required
@permiso_requerido("departamento.eliminar")
def eliminarDepartamento_web():
    if request.method == "POST":
        data = {
            "idDepartamento": request.form.get("idDepartamento"),
        }

        result = Departamento_Service.deleteDepartamento_service(db, data)

        if "error" in result:
            FlashMessages.flash_error(result["error"])
            return redirect(url_for("departamento_template.listaDepartamentos_template"))
        else:
            FlashMessages.flash_success(result["mensaje"])
            return redirect(url_for("departamento_template.listaDepartamentos_template"))

    return redirect(url_for("departamento_template.listaDepartamentos_template"))