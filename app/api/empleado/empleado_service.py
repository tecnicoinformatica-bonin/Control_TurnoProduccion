from app.api.departamento.departamento_service import Departamento_Service
from app.api.empleado.empleado_repository import EmpleadoRepository
from app.api.usuario.usuario_repository import UsuarioRepository
from app.api.usuario.usuario_service import Usuario_Service
from app.extensions.slugify import Slugify

class Empleado_Service():
    @staticmethod
    def getEmpleadoById_service(db, id):
        try:
            data = EmpleadoRepository.getEmpleadoById(db, id)
            empleado = {
                "idEmpleado": data[0],
                "badgeNumber": data[1],
                "firstName": data[2],
                "secondName": data[3],
                "lastName": data[4],
                "lastName2": data[5],
                "position": data[6],
                "idDepartamento": data[7],
                "activo": data[8],
                "idCentro": data[9],
                "idLinea": data[10],
                "idProceso": data[11],
                "idHorario": data[12]
            }
            
            return empleado

        except Exception as ex:
            return {"error": f"No se pudo obtener empleado en el servicio: {str(ex)}"}
        
    @staticmethod
    def getEmpleados_service(db):
        try:
            data = EmpleadoRepository.getEmpleados(db)
            empleados = []
            for row in data:
                empleado = {
                    "idEmpleado": row["idEmpleado"],
                    "badgeNumber": row["badgeNumber"],
                    "firstName": row["firstName"],
                    "secondName": row["secondName"],
                    "lastName": row["lastName"],
                    "lastName2": row["lastName2"],
                    "position": row["position"],
                    "idDepartamento": row["idDepartamento"],
                    "activo": row["activo"],
                    "idCentro": row["idCentro"],
                    "idLinea": row["idLinea"],
                    "idProceso": row["idProceso"],
                    "idHorario": row["idHorario"],
                }
                empleados.append(empleado)
            return empleados

        except Exception as ex:
            return {"error": f"No se pudo obtener empleados en el servicio: {str(ex)}"}

    @staticmethod
    def get_empleados_lista_service(db):
        try:
            data = EmpleadoRepository.get_empleados_lista(db)
            empleados = []
            for row in data:
                empleado = {
                    "idEmpleado": row["idEmpleado"],
                    "badgeNumber": row["badgeNumber"],
                    "nombre_completo": row["nombre_completo"],
                    "position": row["position"],
                    "departamento": row["departamento"],
                    "centro": row["centro"],
                    "linea": row["linea"],
                    "proceso": row["proceso"],
                    "activo": row["activo"],
                    "horario": row["horario"],
                }
                empleados.append(empleado)
            return empleados

        except Exception as ex:
            raise Exception(f"No se pudo obtener empleados en el servicio: {str(ex)}")

    @staticmethod
    def get_empleados_id_nombre_service(db, idUsuario):
        try:
            usuario = Usuario_Service.getUsuarioById_service(db, idUsuario)
            
            if usuario["scope_departamentos_global"] == 1 or usuario["scope_departamentos_global"] == True:
                departamentos = Departamento_Service.getDepartamentos_aplica_horas_extra_service(db)
            else:
                departamentos = UsuarioRepository.getUserDepartmentsById(db, idUsuario)

            ids_Department = [
                d["idDepartamento"]
                for d in departamentos
            ]

            data = EmpleadoRepository.get_empleados_id_nombre(db, ids_Department)
            empleados = []
            for row in data:
                empleado = {
                    "idEmpleado": row["idEmpleado"],
                    "nombre_completo": row["nombre_completo"],
                }
                empleados.append(empleado)
            return empleados

        except Exception as ex:
            raise Exception(f"No se pudo obtener empleados en el servicio: {str(ex)}")
    
    @staticmethod
    def get_full_name_empleados_service(db):
        try:
            data = EmpleadoRepository.get_full_name_empleados(db)
            empleados = []
            for row in data:
                empleado = {
                    "nombre_completo": row["nombre_completo"],
                }
                empleados.append(empleado)
            return empleados

        except Exception as ex:
            return {"error": f"No se pudo obtener empleados en el servicio: {str(ex)}"}
    
    @staticmethod
    def getActiveEmpleadosByDepartment_service(db, idDepartamento):
        try:
            data = EmpleadoRepository.getActiveEmpleadosByDepartment(db, idDepartamento)
            empleados = []
            for row in data:
                empleado = {
                    "idEmpleado": row["idEmpleado"],
                    "badgeNumber": row["badgeNumber"],
                    "firstName": row["firstName"],
                    "secondName": row["secondName"],
                    "lastName": row["lastName"],
                    "lastName2": row["lastName2"],
                    "position": row["position"],
                    "idDepartamento": row["idDepartamento"],
                    "activo": row["activo"],
                    "idCentro": row["idCentro"],
                    "idLinea": row["idLinea"],
                    "idProceso": row["idProceso"],
                    "hora_inicio": row["hora_inicio"],
                    "hora_fin": row["hora_fin"],
                }
                empleados.append(empleado)
            return empleados

        except Exception as ex:
            return {"error": f"No se pudo obtener empleados activos en el servicio: {str(ex)}"}
    
    @staticmethod
    def get_filter_empleados_by_department_service(db, idDepartamento):
        try:
            data = EmpleadoRepository.get_filter_empleados_by_department(db, idDepartamento)
            empleados = []
            for row in data:
                empleado = {
                    "idEmpleado": row["idEmpleado"],
                    "badgeNumber": row["badgeNumber"],
                    "nombre_completo": row["nombre_completo"],
                }
                empleados.append(empleado)
            return empleados

        except Exception as ex:
            return {"error": f"No se pudo obtener empleados activos en el servicio: {str(ex)}"}
            
    @staticmethod
    def createEmpleado_service(db, data):
        try:
            idEmpleado = data.get("idEmpleado")
            badgeNumber = data.get("badgeNumber")
            firstName = data.get("firstName")
            secondName = data.get("secondName")
            lastName = data.get("lastName")
            lastName2 = data.get("lastName2")
            position = data.get("position")
            idDepartamento = data.get("idDepartamento")
            activo = bool(data.get("activo"))
            idCentro = data.get("idCentro")
            idLinea = data.get("idLinea")
            idProceso = data.get("idProceso")
            idHorario = data.get("idHorario")

            required_fields = {
                    "idEmpleado": idEmpleado, 
                    "badgeNumber": badgeNumber, 
                    "firstName": firstName, 
                    "lastName": lastName, 
                    "position": position, 
                    "idDepartamento": idDepartamento,
                    "idCentro": idCentro,
                    "idHorario": idHorario,
                }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return EmpleadoRepository.createEmpleado(db, idEmpleado, badgeNumber, firstName, secondName, lastName, lastName2, position, idDepartamento, activo, idCentro, idLinea, idProceso, idHorario)
        
        except Exception as ex:
            return {"error": f"No se pudo crear el empleado en el servicio: {str(ex)}"}
        
    @staticmethod
    def updateEmpleado_service(db, data):
        try:
            oldIdEmpleado = data.get("oldIdEmpleado")
            oldBadgeNumber = data.get("oldBadgeNumber")
            idEmpleado = data.get("idEmpleado")
            badgeNumber = data.get("badgeNumber")
            firstName = data.get("firstName")
            secondName = data.get("secondName")
            lastName = data.get("lastName")
            lastName2 = data.get("lastName2")
            position = data.get("position")
            idDepartamento = data.get("idDepartamento")
            activo = bool(data.get("activo"))
            idCentro = data.get("idCentro")
            idLinea = data.get("idLinea")
            idProceso = data.get("idProceso")
            idHorario = data.get("idHorario")

            required_fields = {
                    "idEmpleado": idEmpleado, 
                    "badgeNumber": badgeNumber, 
                    "firstName": firstName, 
                    "lastName": lastName, 
                    "position": position, 
                    "idDepartamento": idDepartamento,
                    "oldIdEmpleado": oldIdEmpleado,
                    "oldBadgeNumber": oldBadgeNumber,
                    "idCentro": idCentro,
                    "idHorario": idHorario,
                }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return EmpleadoRepository.updateEmpleado(
                db,
                idEmpleado,
                badgeNumber,
                firstName,
                secondName,
                lastName,
                lastName2,
                position,
                idDepartamento,
                activo,
                idCentro,
                oldIdEmpleado,
                idLinea,
                idProceso,
                idHorario,
                oldBadgeNumber
            )
        
        except Exception as ex:
            return {"error": f"No se pudo modificar el empleado en el servicio: {str(ex)}"}
        
    @staticmethod
    def deleteEmpleado_service(db, data):
        try:
            idEmpleado = data.get("idEmpleado")
            
            if not idEmpleado:
                return {"error": "ID del empleado es requerido."}
            
            return EmpleadoRepository.deleteEmpleado(db, idEmpleado)
        
        except Exception as ex:
            return {"error": f"No se pudo eliminar el empleado en el servicio: {str(ex)}"}