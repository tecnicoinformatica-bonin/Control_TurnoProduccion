from app.api.centro_de_costo.centro_de_costo_repository import Centro_de_costoRepository
from app.extensions.slugify import Slugify

class Centro_de_costo_Service():
    @staticmethod
    def getCentros_de_costo_service(db):
        try:
            data = Centro_de_costoRepository.getCentros_de_costo(db)
            centros_de_costo = []
            for row in data:
                centro_de_costo = {
                    "idCentro": row["idCentro"], 
                    "nombre_centro": row["nombre_centro"], 
                    "idDepartamento": row["idDepartamento"], 
                }
                centros_de_costo.append(centro_de_costo)
            return centros_de_costo

        except Exception as ex:
            return {"mensaje": f"No se pudo obtener centros de costo en el servicio: {str(ex)}"}
    
    @staticmethod
    def get_centro_de_costo_by_name_and_department_service(db, nombre_centro, idDepartamento):
        try:
            data = Centro_de_costoRepository.get_centro_de_costo_by_name_and_department(db, nombre_centro, idDepartamento)
            centro_de_costo = {
                "idCentro": data["idCentro"], 
                "nombre_centro": data["nombre_centro"], 
                "idDepartamento": data["idDepartamento"], 
            }
            
            return centro_de_costo

        except Exception as ex:
            return {"mensaje": f"No se pudo obtener centros de costo en el servicio: {str(ex)}"}
    
    @staticmethod
    def get_centros_de_costo_detalle_service(db):
        try:
            data = Centro_de_costoRepository.get_centros_de_costo_detalle(db)
            centros_de_costo = []
            for row in data:
                centro_de_costo = {
                    "idCentro": row["idCentro"], 
                    "nombre_centro": row["nombre_centro"], 
                    "nombre_departamento": row["nombre_departamento"], 
                }
                centros_de_costo.append(centro_de_costo)
            return centros_de_costo

        except Exception as ex:
            return {"mensaje": f"No se pudo obtener centros de costo en el servicio: {str(ex)}"}
            
    @staticmethod
    def getCentros_de_costoById_service(db, idCentro):
        try:
            data = Centro_de_costoRepository.getCentro_de_costoById(db, idCentro)
            centro_de_costo = {
                "idCentro": data["idCentro"],
                "nombre_centro": data["nombre_centro"],
                "idDepartamento": data["idDepartamento"],
            }

            return centro_de_costo

        except Exception as ex:
            return {"mensaje": f"No se pudo obtener centros de costo en el servicio: {str(ex)}"}
            
    @staticmethod
    def getCentros_de_costoByDepartment_service(db, idDepartamento):
        try:
            data = Centro_de_costoRepository.getCentros_de_costoByDepartment(db, idDepartamento)
            centros_de_costo = []
            for row in data:
                centro_de_costo = {
                    "idCentro": row["idCentro"],
                    "nombre_centro": row["nombre_centro"],
                    "idDepartamento": row["idDepartamento"],
                }
                centros_de_costo.append(centro_de_costo)
                
            return centros_de_costo

        except Exception as ex:
            return {"mensaje": f"No se pudo obtener centros de costo en el servicio: {str(ex)}"}
            
    @staticmethod
    def createCentro_de_costo_service(db, data):
        try:
            nombre_centro = data.get("nombre_centro")
            idDepartamento = data.get("idDepartamento")
            
            required_fields = {
                    "nombre_centro": nombre_centro, 
                    "idDepartamento": idDepartamento, 
                }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return Centro_de_costoRepository.createCentro_de_costo(db, nombre_centro, idDepartamento)
        
        except Exception as ex:
            return {"error": f"No se pudo crear el centro de costo en el servicio: {str(ex)}"}
        
    @staticmethod
    def updateCentro_de_costo_service(db, data):
        try:
            idCentro = data.get("idCentro")
            nombre_centro = data.get("nombre_centro")
            idDepartamento = data.get("idDepartamento")

            required_fields = {
                    "idCentro": idCentro, 
                    "nombre_centro": nombre_centro, 
                    "idDepartamento": idDepartamento, 
                }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return Centro_de_costoRepository.updateCentro_de_costo(db, idCentro, nombre_centro, idDepartamento)
        
        except Exception as ex:
            return {"error": f"No se pudo modificar el centro de costo en el serivico: {str(ex)}"}
        
    @staticmethod
    def deleteCentro_de_costo_service(db, data):
        try:
            idCentro = data.get("idCentro")
            
            if not idCentro:
                return {"error": "ID de la línea es requerido."}
            
            return Centro_de_costoRepository.deleteCentro_de_costo(db, idCentro)
        
        except Exception as ex:
            return {"error": f"No se pudo eliminar el centro de costo en el servicio: {str(ex)}"}

    @staticmethod
    def exist_centro(db, nombreCentro_input, idDepartamento):
        try:
            centros = Centro_de_costo_Service.getCentros_de_costo_service(db)

            avaliable = any(
                Slugify.slugify(nombreCentro_input) == Slugify.slugify(c["nombre_centro"])
                and int(idDepartamento) == int(c["idDepartamento"])
                for c in centros
            )

            return {
                "available": not avaliable,
            }

        except Exception as ex:
            raise Exception(f"No se pudo validar en el servicio: {str(ex)}")