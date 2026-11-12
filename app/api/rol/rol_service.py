from app.api.rol.rol_repository import RolRepository

class Rol_Service():
    @staticmethod
    def getRoles_service(db):
        try:
            data = RolRepository.getRoles(db)
            roles = []
            for row in data:
                rol = {
                    "idRol": row["idRol"],
                    "nombre_rol": row["nombre_rol"],
                    "descripcion_rol": row["descripcion_rol"],
                }
                roles.append(rol)
            return roles

        except Exception as ex:
            raise Exception(ex)

    @staticmethod
    def get_roles_por_usuario_service(db, idUsuario):
        try:
            data = RolRepository.get_roles_por_usuario(db, idUsuario)
            roles = []
            for row in data:
                rol = {
                    "idRol": row["idRol"],
                    "nombre_rol": row["nombre_rol"],
                    "descripcion_rol": row["descripcion_rol"],
                    "asignado": True if row["asignado"] == 1 else False,
                }
                roles.append(rol)
            return roles

        except Exception as ex:
            raise Exception(f"Error en servicio: {str(ex)}")
            
    @staticmethod
    def createRol_service(db, data):
        try:
            nombre_rol = data.get("nombre_rol")
            descripcion_rol = data.get("descripcion_rol")
            
            required_fields = {
                    "nombre_rol": nombre_rol, 
                    "descripcion_rol": descripcion_rol, 
                }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return RolRepository.createRol(db, nombre_rol, descripcion_rol)
        
        except Exception as ex:
            return {"error": f"No se pudo crear el rol. {ex}"}
        
    @staticmethod
    def updateRol_service(db, data):
        try:
            idRol = data.get("idRol")
            nombre_rol = data.get("nombre_rol")
            descripcion_rol = data.get("descripcion_rol")

            required_fields = {
                    "idRol": idRol, 
                    "nombre_rol": nombre_rol, 
                    "descripcion_rol": descripcion_rol, 
                }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return RolRepository.updateRol(db, idRol, nombre_rol, descripcion_rol)
        
        except Exception as ex:
            return {"error": f"No se pudo modificar el rol. {ex}"}
        
    @staticmethod
    def deleteRol_service(db, data):
        try:
            idRol = data.get("idRol")
            
            if not idRol:
                return {"error": "ID del rol es requerido."}
            
            return RolRepository.deleteRol(db, idRol)
        
        except Exception as ex:
            return {"error": f"No se pudo eliminar el rol. {ex}"}