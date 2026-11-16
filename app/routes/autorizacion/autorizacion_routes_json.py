from flask import Blueprint, jsonify, request
from flask_login import login_required
from app.api.autorizacion.autorizacion_service import Autorizacion_Service
from app.core.auth.permiso_requerido_decorator import permiso_requerido
from app.extensions.db import db

autorizacion_json_bp = Blueprint("autorizacion_json_bp", __name__)

@autorizacion_json_bp.route("/get_autorizaciones", methods=["GET"])
@login_required
@permiso_requerido('autorizacion.ver')
def get_autorizaciones():
    data = Autorizacion_Service.getAutorizaciones_service(db)
    if not data:
        return jsonify([]), 200

    return jsonify(data), 200

@autorizacion_json_bp.route("/get_autorizaciones_lista", methods=["GET"])
@login_required
@permiso_requerido('autorizacion.verGeneral')
def get_autorizaciones_lista():
    data = Autorizacion_Service.get_autorizaciones_lista_service(db)
    if not data:
        return jsonify([]), 200

    return jsonify(data), 200

@autorizacion_json_bp.route("/get_detalles_autorizaciones/<string:from_date>/<string:to_date>/<int:idDepartamento>", methods=["GET"])
@login_required
@permiso_requerido('autorizacion.ver')
def get_detalles_autorizaciones(from_date, to_date, idDepartamento):
    data = Autorizacion_Service.get_detalles_autorizaciones_service(db, from_date, to_date, idDepartamento)
    if not data:
        return jsonify([]), 200

    return jsonify(data), 200

@autorizacion_json_bp.route("/get_autorizaciones_por_empleado/<int:idEmpleado>/<string:from_date>/<string:to_date>", methods=["GET"])
@login_required
@permiso_requerido('autorizacion.ver')
def get_autorizaciones_por_empleado(idEmpleado, from_date, to_date):
    data = Autorizacion_Service.get_autorizaciones_por_empleado_service(db, idEmpleado, from_date, to_date)
    if not data:
        return jsonify([]), 200

    return jsonify(data), 200

@autorizacion_json_bp.route("/guardar_autorizacion_service", methods=["POST", "PUT"])
@login_required
@permiso_requerido('autorizacion.autorizarHorasExtra')
def guardar_autorizacion_service():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No se enviaron datos"}), 400

    result = Autorizacion_Service.guardar_autorizacion_service(db, data)
    return jsonify(result), 200
