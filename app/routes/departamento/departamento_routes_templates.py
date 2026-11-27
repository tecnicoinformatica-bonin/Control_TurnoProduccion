from flask import Blueprint, render_template, abort
from flask_login import login_required

from app.api.departamento.departamento_service import Departamento_Service
from app.core.auth.permiso_requerido_decorator import permiso_requerido
from app.extensions.db import db

departamento_template_bp = Blueprint(
    "departamento_template",
    __name__,
    template_folder="../../templates"
)

@departamento_template_bp.route("/listaDepartamentos")
@login_required
@permiso_requerido("departamento.ver")
def listaDepartamentos_template():
        
    return render_template(
        f"departamento/listaDepartamentos.html", 
    )

