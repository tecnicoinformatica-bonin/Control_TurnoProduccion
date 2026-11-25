from app.api.linea.linea_repository import LineaRepository
from app.extensions.slugify import Slugify

class Linea_Service():
    @staticmethod
    def getLineas_service(db):
        try:
            data = LineaRepository.getLineas(db)
            lineas = []
            for row in data:
                linea = {
                    "idLinea": row[0],
                    "nombre_linea": row[1],
                    "idCentro": row[2],
                    "minimo_requerido": row[3],
                }
                lineas.append(linea)
            return lineas

        except Exception as ex:
            return {"error": f"No se pudo obtener líneas en servicio: {str(ex)}"}

    @staticmethod
    def get_lineas_details_service(db):
        try:
            data = LineaRepository.get_lineas_details(db)
            lineas = []
            for row in data:
                linea = {
                    "idLinea": row["idLinea"],
                    "nombre_linea": row["nombre_linea"],
                    "departamento": row["departamento"],
                    "minimo_requerido": row["minimo_requerido"],
                }
                lineas.append(linea)
            return lineas

        except Exception as ex:
            return {"error": f"No se pudo obtener líneas en servicio: {str(ex)}"}
    
    @staticmethod
    def getLineasByDepartment_service(db, idDepartamento):
        try:
            data = LineaRepository.getLineasByDepartment(db, idDepartamento)
            lineas = []
            for row in data:
                linea = {
                    "idLinea": row["idLinea"],
                    "nombre_linea": row["nombre_linea"],
                    "idDepartamento": row["idDepartamento"],
                    "minimo_requerido": row["minimo_requerido"],
                }
                lineas.append(linea)
            return lineas

        except Exception as ex:
            return {"error": f"No se pudo obtener líneas en servicio: {str(ex)}"}
    
    @staticmethod
    def getLineaById_service(db, idLinea):
        try:
            data = LineaRepository.getLineaById(db, idLinea)
            linea = {
                "idLinea": data[0], 
                "nameLinea": data[1], 
                "idDepartamento": data[2], 
                "minimo_requerido": data[3],
            }
            
            return linea

        except Exception as ex:
            return {"error": f"No se pudo obtener líneas en servicio: {str(ex)}"}
            
    @staticmethod
    def createLinea_service(db, data):
        try:
            nombre_linea = data.get("nombre_linea")
            idCentro = data.get("idCentro")
            minimo_requerido = data.get("minimo_requerido")
            
            required_fields = {
                "nombre_linea": nombre_linea, 
                "idCentro": idCentro, 
                "minimo_requerido": minimo_requerido, 
            }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return LineaRepository.createLinea(db, nombre_linea, idCentro, minimo_requerido)
        
        except Exception as ex:
            return {"error": f"No se pudo crear la línea en el servicio. {str(ex)}"}
        
    @staticmethod
    def updateLinea_service(db, data):
        try:
            idLinea = data.get("idLinea")
            nameLinea = data.get("nameLinea")
            idDepartamento = data.get("idDepartamento")
            minimo_requerido = data.get("minimo_requerido")

            required_fields = {
                    "idLinea": idLinea, 
                    "nameLinea": nameLinea, 
                    "idDepartamento": idDepartamento, 
                    "minimo_requerido": minimo_requerido, 
                }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return LineaRepository.updateLinea(db, idLinea, nameLinea, idDepartamento, minimo_requerido)
        
        except Exception as ex:
            return {"error": f"No se pudo modificar la línea. {str(ex)}"}
        
    @staticmethod
    def deleteLinea_service(db, data):
        try:
            idLinea = data.get("idLinea")
            
            if not idLinea:
                return {"error": "ID de la línea es requerido."}
            
            return LineaRepository.deleteLinea(db, idLinea)
        
        except Exception as ex:
            return {"error": f"No se pudo eliminar la línea. {str(ex)}"}

    @staticmethod
    def exist_linea(db, nombre_linea, idDepartamento):
        try:
            lineas = Linea_Service.getLineas_service(db)

            avaliable = any(
                Slugify.slugify(nombre_linea) == Slugify.slugify(l["nombre_linea"])
                and int(idDepartamento) == int(l["idDepartamento"])
                for l in lineas
            )

            return {
                "available": not avaliable
            }

        except Exception as ex:
            raise Exception(f"No se pudo validar en el servicio: {str(ex)}")