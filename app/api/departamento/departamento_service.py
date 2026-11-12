from app.api.departamento.departamento_repository import DepartamentoRepository
from app.extensions.slugify import Slugify

class Departamento_Service():
    @staticmethod
    def getDepartamentoById_service(db, idDepartamento):
        try:
            data = DepartamentoRepository.getDepartamentoById(db, idDepartamento)
            department = {
                "idDepartamento": data[0],
                "nombre_departamento": data[1],
                "aplica_horas_extra" : data[2],
                "nameSlug": Slugify.slugify(data[1]),
                "dept_color": data[3],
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
                    "idDepartamento": row[0],
                    "nombre_departamento": row[1],
                    "aplica_horas_extra" : row[2],
                    "nameSlug": Slugify.slugify(row[1]),
                    "dept_color": row[3],
                }
                departments.append(department)
            return departments

        except Exception as ex:
            return {"error": f"No se pudo obtener el departamento en el servicio: {str(ex)}"}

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
                    "idDepartamento": row[0],
                    "nombre_departamento": row[1],
                    "aplica_horas_extra" : row[2],
                    "nameSlug": Slugify.slugify(row[1]),
                    "dept_color": row[3],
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

            if not nombre_departamento:
                return {"error": "ID y Nombre del departamento son requeridos."}
            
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