from flask import Blueprint, render_template, abort
from flask_login import current_user, login_required

from app.api.autorizacion.autorizacion_service import Autorizacion_Service
from app.api.departamento.departamento_service import Departamento_Service
from app.api.empleado.empleado_service import Empleado_Service
from app.api.usuario.usuario_repository import UsuarioRepository
from app.core.auth.permiso_requerido_decorator import permiso_requerido
from app.extensions.db import db

autorizacion_template_bp = Blueprint(
    "autorizacion_template",
    __name__,
    template_folder="../../templates"
)

@autorizacion_template_bp.route("/autorizacion_horas/<string:from_date>/<string:to_date>/<int:idDepartamento>")
@login_required
@permiso_requerido("autorizacion.ver")
def autorizacion_horas_template(from_date, to_date, idDepartamento):
    autorizaciones = Autorizacion_Service.getAutorizaciones_service(db)
    departamentos = Departamento_Service.getDepartamentos_service(db)

    departamentos_usuario = UsuarioRepository.getUserDepartmentsById(db, current_user.id)
    
    idDepartamento_value = idDepartamento
    from_date_value = from_date
    to_date_value = to_date

    return render_template(
        f"autorizacion/autorizacion_horas.html", 
        autorizaciones = autorizaciones,
        departamentos = departamentos,
        idDepartamento_value = idDepartamento_value,
        from_date_value = from_date_value,
        to_date_value = to_date_value,
    )

@autorizacion_template_bp.route("/parametros_autorizacion_horas")
@login_required
@permiso_requerido("autorizacion.ver")
def parametros_autorizacion_horas_template():
    departamentos = Departamento_Service.getDepartamentos_aplica_horas_extra_service(db)
    departamentos_usuario = UsuarioRepository.getUserDepartmentsById(db, current_user.id)
    empleados = Empleado_Service.get_empleados_id_nombre_service(db, current_user.id)
        
    return render_template(
        f"autorizacion/parametros_autorizacion_horas.html", 
        departamentos = departamentos,
        departamentos_usuario = departamentos_usuario,
        empleados = empleados,
    )

@autorizacion_template_bp.route("/listaAutorizaciones")
@login_required
@permiso_requerido("autorizacion.verGeneral")
def listaAutorizaciones_template():
    empleados = Empleado_Service.get_empleados_id_nombre_service(db, current_user.id)

    return render_template(
        f"autorizacion/listaAutorizaciones.html", 
        empleados = empleados,
    )