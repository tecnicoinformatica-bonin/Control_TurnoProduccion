from app.api.permiso.permiso_repository import PermisoRepository
from app.extensions.slugify import Slugify

class Permiso_Service():
    @staticmethod
    def getPermisos_service(db):
        try:
            data = PermisoRepository.getPermisos(db)
            permisos = []
            for row in data:
                permiso = {
                    "idPermiso": row[0], 
                    "nombre_permiso": row[1], 
                    "descripcion_permiso": row[2], 
                }
                permisos.append(permiso)
            return permisos

        except Exception as ex:
            return {"error": f"No se pudo obtener permisos en servicio: {str(ex)}"}

    @staticmethod
    def get_permisos_asignados_por_rol_service(db, idRol):
        try:
            data = PermisoRepository.get_permisos_asignados_por_rol(db, idRol)
            permisos = []
            for row in data:
                permiso = {
                    "idPermiso": row["idPermiso"],
                    "nombre_permiso": row["nombre_permiso"],
                    "descripcion_permiso": row["descripcion_permiso"],
                    "asignado": row["asignado"],
                }
                permisos.append(permiso)
            return permisos

        except Exception as ex:
            return {"error": f"No se pudo obtener permisos asignados por usuario en servicio: {str(ex)}"}

    @staticmethod
    def get_permisos_asignados_por_usuario_service(db, idUsuario):
        try:
            data = PermisoRepository.get_permisos_asignados_por_usuario(db, idUsuario)
            permisos = []
            for row in data:
                permiso = {
                    "idPermiso": row["idPermiso"],
                    "nombre_permiso": row["nombre_permiso"],
                    "descripcion_permiso": row["descripcion_permiso"],
                    "asignado": True if row["asignado"] == 1 else False,
                }
                permisos.append(permiso)
            return permisos

        except Exception as ex:
            return {"error": f"No se pudo obtener permisos asignados por usuario en servicio: {str(ex)}"}
    
    @staticmethod
    def getPermisoById_service(db, idPermiso):
        try:
            data = PermisoRepository.getPermisoById(db, idPermiso)
            permiso = {
                "idPermiso": data[0],
                "nombre_permiso": data[1],
                "descripcion_permiso": data[2],
            }
            
            return permiso

        except Exception as ex:
            return {"error": f"No se pudo obtener líneas en servicio: {str(ex)}"}
            
    @staticmethod
    def createPermiso_service(db, data):
        try:
            nombre_permiso = data.get("nombre_permiso")
            descripcion_permiso = data.get("descripcion_permiso")
            
            required_fields = {
                    "nombre_permiso": nombre_permiso, 
                    "descripcion_permiso": descripcion_permiso, 
                }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return PermisoRepository.createPermiso(db, nombre_permiso, descripcion_permiso)
        
        except Exception as ex:
            return {"error": f"No se pudo crear la línea. {ex}"}
        
    @staticmethod
    def updatePermiso_service(db, data):
        try:
            idPermiso = data.get("idPermiso")
            nombre_permiso = data.get("nombre_permiso")
            descripcion_permiso = data.get("descripcion_permiso")

            required_fields = {
                    "idPermiso": idPermiso, 
                    "nombre_permiso": nombre_permiso, 
                    "descripcion_permiso": descripcion_permiso, 
                }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return PermisoRepository.updatePermiso(db, idPermiso, nombre_permiso, descripcion_permiso)
        
        except Exception as ex:
            return {"error": f"No se pudo modificar la línea. {ex}"}
        
    @staticmethod
    def deletePermiso_service(db, data):
        try:
            idPermiso = data.get("idPermiso")
            
            if not idPermiso:
                return {"error": "ID de la línea es requerido."}
            
            return PermisoRepository.deletePermiso(db, idPermiso)
        
        except Exception as ex:
            return {"error": f"No se pudo eliminar la línea. {ex}"}