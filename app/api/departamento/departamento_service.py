from app.api.departamento.departamento_repository import DepartamentoRepository
from app.extensions.slugify import Slugify

class Departamento_Service():
    @staticmethod
    def getDepartamentoById_service(db, idDepartamento):
        try:
            data = DepartamentoRepository.getDepartamentoById(db, idDepartamento)
            department = {
                "idDepartamento": data["idDepartamento"],
                "nombre_departamento": data["nombre_departamento"],
                "aplica_horas_extra" : data["aplica_horas_extra"],
                "nameSlug": Slugify.slugify(data["nombre_departamento"]),
                "dept_color": data["dept_color"] if data["dept_color"] is not None else None,
            }
            return department

        except Exception as ex:
            return {"error": f"No se pudo obtener el departamento en el servicio: {str(ex)}"}
    
    @staticmethod
    def getDepartamentos_service(db):
        try:
            data = DepartamentoRepository.getDepartamentos(db)
            departments = []
            for row in data:
                department = {
                    "idDepartamento": row["idDepartamento"],
                    "nombre_departamento": row["nombre_departamento"],
                    "aplica_horas_extra" : row["aplica_horas_extra"],
                    "nameSlug": Slugify.slugify(row["nombre_departamento"]),
                    "dept_color": row["dept_color"],
                }
                departments.append(department)

            return departments

        except Exception as ex:
            raise Exception (f"No se pudo obtener el departamento en el servicio: {str(ex)}")

    @staticmethod
    def get_departamentos_por_usuario_service(db, idUsuario):
        try:
            data = DepartamentoRepository.get_departamentos_por_usuario(db, idUsuario)
            departments = []
            for row in data:
                department = {
                    "idDepartamento": row["idDepartamento"],
                    "nombre_departamento": row["nombre_departamento"],
                    "asignado" : True if row["asignado"] == 1 else False,
                }
                departments.append(department)

            return departments

        except Exception as ex:
            raise Exception(f"No se pudo obtener el departamento en el servicio: {str(ex)}")
         
    @staticmethod
    def getDepartamentos_aplica_horas_extra_service(db):
        try:
            data = DepartamentoRepository.getDepartamentos_aplica_horas_extra(db)
            departamentos = []
            for row in data:
                departamento = {
                    "idDepartamento": row["idDepartamento"],
                    "nombre_departamento": row["nombre_departamento"],
                    "aplica_horas_extra" : row["aplica_horas_extra"],
                    "nameSlug": Slugify.slugify(row["nombre_departamento"]),
                    "dept_color": row["dept_color"] if row["dept_color"] is not None else None,
                }
                departamentos.append(departamento)

            return departamentos

        except Exception as ex:
            return {"error": f"No se pudo obtener los departamentos en el servicio: {str(ex)}"}
        
    @staticmethod
    def createDepartamento_service(db, data):
        try:
            nombre_departamento = data.get("nombre_departamento")
            aplica_horas_extra = bool(data.get("aplica_horas_extra"))
            dept_color = data.get("dept_color")

            required_fields = {
                "nombre_departamento": nombre_departamento,
                "aplica_horas_extra": aplica_horas_extra,
            }

            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return DepartamentoRepository.createDepartamento(db, nombre_departamento, aplica_horas_extra, dept_color)
        
        except Exception as ex:
            return {"error": f"No se pudo crear el departamento en el servicio {str(ex)}"}
        
    @staticmethod
    def updateDepartamento_service(db, data):
        try:
            idDepartamento = data.get("idDepartamento")
            nombre_departamento = data.get("nombre_departamento")
            aplica_horas_extra = bool(data.get("aplica_horas_extra"))
            dept_color = data.get("dept_color")

            if not idDepartamento or not nombre_departamento:
                return {"error": "ID y Nombre del departamento son requeridos."}
            
            return DepartamentoRepository.updateDepartamento(db, idDepartamento, nombre_departamento, aplica_horas_extra, dept_color)
        
        except Exception as ex:
            return {"error": f"No se pudo modificar el departamento en el servicio: {str(ex)}"}
        
    @staticmethod
    def deleteDepartamento_service(db, data):
        try:
            idDepartamento = data.get("idDepartamento")
            
            if not idDepartamento:
                return {"error": "ID del departamento es requerido."}
            
            return DepartamentoRepository.deleteDepartamento(db, idDepartamento)
        
        except Exception as ex:
            return {"error": f"No se pudo eliminar el departamento en el servicio: {str(ex)}"}