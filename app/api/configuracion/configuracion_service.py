from time import time

from app.api.configuracion.configuracion_repository import ConfiguracionRepository

class Configuracion_Service():
    _cache = {}
    _expira = 0

    @staticmethod
    def get_config(db, clave_configuracion):
        if time() > Configuracion_Service._expira:
            configuraciones = ConfiguracionRepository.getConfiguraciones(db)

            Configuracion_Service._cache = {
                row["clave_configuracion"]: row
                for row in configuraciones
            }
            Configuracion_Service._expira = time() + 300  # 5 minutos

        return Configuracion_Service._cache.get(clave_configuracion)
    
    @staticmethod
    def get_value(db, clave_configuracion, default=None):

        config = Configuracion_Service.get_config(db, clave_configuracion)

        if not config:
            return default

        valor_configuracion = config["valor_configuracion"]
        tipo_configuracion = config["tipo_configuracion"]

        if tipo_configuracion == "INT":
            return int(valor_configuracion)

        if tipo_configuracion == "FLOAT":
            return float(valor_configuracion)
        
        if tipo_configuracion == "STRING":
            return str(valor_configuracion)

        if tipo_configuracion == "BOOL":
            return str(valor_configuracion).lower() in (
                "true",
                "1",
                "si",
                "sí",
                1
            )

        return valor_configuracion

    @staticmethod
    def getConfiguracionById_service(db, idConfiguracion):
        try:
            data = ConfiguracionRepository.getConfiguracionById(db, idConfiguracion)
            configuracion = {
                "idConfiguracion": data["idConfiguracion"],
                "categoria_configuracion": data["categoria_configuracion"],
                "clave_configuracion": data["clave_configuracion"],
                "valor_configuracion": data["valor_configuracion"],
                "tipo_configuracion": data["tipo_configuracion"],
                "descripcion_configuracion": data["descripcion_configuracion"],
            }

            return configuracion

        except Exception as ex:
            raise Exception(f"No se pudo obtener configuracion en el servicio: {str(ex)}")
    
    @staticmethod
    def getConfiguracionByCategoria_service(db, categoria_configuracion):
        try:
            data = ConfiguracionRepository.getConfiguracionByCategoria(db, categoria_configuracion)
            configuraciones = []
            for row in data:
                configuracion = {
                    "idConfiguracion": row["idConfiguracion"],
                    "categoria_configuracion": row["categoria_configuracion"],
                    "clave_configuracion": row["clave_configuracion"],
                    "valor_configuracion": row["valor_configuracion"],
                    "tipo_configuracion": row["tipo_configuracion"],
                    "descripcion_configuracion": row["descripcion_configuracion"],
                }
                configuraciones.append(configuracion)
                
            return configuraciones

        except Exception as ex:
            raise Exception(f"No se pudo obtener configuracion en el servicio: {str(ex)}")
        
    @staticmethod
    def getConfiguraciones_service(db):
        try:
            data = ConfiguracionRepository.getConfiguraciones(db)
            configuraciones = []
            for row in data:
                configuracion = {
                    "idConfiguracion": row["idConfiguracion"],
                    "categoria_configuracion": row["categoria_configuracion"],
                    "clave_configuracion": row["clave_configuracion"],
                    "valor_configuracion": row["valor_configuracion"],
                    "tipo_configuracion": row["tipo_configuracion"],
                    "descripcion_configuracion": row["descripcion_configuracion"],
                }
                
                configuraciones.append(configuracion)
            return configuraciones

        except Exception as ex:
            raise Exception(f"No se pudo obtener configuracion en el servicio: {str(ex)}")
            
    @staticmethod
    def getConfiguracionesByClave_service(db, clave_configuracion):
        try:
            data = ConfiguracionRepository.getConfiguracionesByClave(db, clave_configuracion)
            configuracion = {
                "idConfiguracion": data["idConfiguracion"],
                "categoria_configuracion": data["categoria_configuracion"],
                "clave_configuracion": data["clave_configuracion"],
                "valor_configuracion": data["valor_configuracion"],
                "tipo_configuracion": data["tipo_configuracion"],
                "descripcion_configuracion": data["descripcion_configuracion"],
            }

            return configuracion

        except Exception as ex:
            raise Exception(f"No se pudo obtener configuracion en el servicio: {str(ex)}")
            
    @staticmethod
    def createConfiguracion_service(db, data):
        try:
            categoria_configuracion = data.get("categoria_configuracion")
            clave_configuracion = data.get("clave_configuracion")
            valor_configuracion = data.get("valor_configuracion")
            tipo_configuracion = data.get("tipo_configuracion")
            descripcion_configuracion = data.get("descripcion_configuracion")
            
            required_fields = {
                "categoria_configuracion": categoria_configuracion,
                "clave_configuracion": clave_configuracion,
                "valor_configuracion": valor_configuracion,
                "tipo_configuracion": tipo_configuracion,
                "descripcion_configuracion": descripcion_configuracion,
            }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            resultado = ConfiguracionRepository.createConfiguracion(db, categoria_configuracion, clave_configuracion, valor_configuracion, tipo_configuracion, descripcion_configuracion)
            
            if not isinstance(resultado, dict) or "error" not in resultado:
                Configuracion_Service._cache = {}
                Configuracion_Service._expira = 0

            return {
                "resultado": resultado,
                "mensaje": "Acción completa",                
            }
        
        except Exception as ex:
            raise Exception(f"No se pudo crear el configuracion. {str(ex)}")
        
    @staticmethod
    def updateConfiguracion_service(db, data):
        try:
            idConfiguracion = data.get("idConfiguracion")
            categoria_configuracion = data.get("categoria_configuracion")
            clave_configuracion = data.get("clave_configuracion")
            valor_configuracion = data.get("valor_configuracion")
            tipo_configuracion = data.get("tipo_configuracion")
            descripcion_configuracion = data.get("descripcion_configuracion")

            required_fields = {
                "idConfiguracion": idConfiguracion,
                "categoria_configuracion": categoria_configuracion,
                "clave_configuracion": clave_configuracion,
                "valor_configuracion": valor_configuracion,
                "tipo_configuracion": tipo_configuracion,
                "descripcion_configuracion": descripcion_configuracion,
            }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            resultado = ConfiguracionRepository.updateConfiguracion(db, idConfiguracion, categoria_configuracion, clave_configuracion, valor_configuracion, tipo_configuracion, descripcion_configuracion)

            if not isinstance(resultado, dict) or "error" not in resultado:
                Configuracion_Service._cache = {}
                Configuracion_Service._expira = 0

            return {
                "resultado": resultado,
                "mensaje": "Acción completa",                
            }
        
        except Exception as ex:
            raise Exception(f"No se pudo modificar el configuracion. {str(ex)}")
        
    @staticmethod
    def deleteConfiguracion_service(db, data):
        try:
            idConfiguracion = data.get("idConfiguracion")
            
            if not idConfiguracion:
                return {"error": "ID del configuracion es requerido."}
            
            resultado = ConfiguracionRepository.deleteConfiguracion(db, idConfiguracion)

            if not isinstance(resultado, dict) or "error" not in resultado:
                Configuracion_Service._cache = {}
                Configuracion_Service._expira = 0

            return {
                "resultado": resultado,
                "mensaje": "Acción completa",                
            }
        
        except Exception as ex:
            raise Exception(f"No se pudo eliminar le configuracion. {str(ex)}")