from flask import current_app

from app.api.calendario_feriados.calendario_feriados_repository import FeriadoRepository

class Feriado_Service():
    @staticmethod
    def getFeriados_service(db):
        try:
            data = FeriadoRepository.getFeriados(db)
            feriados = []
            for row in data:
                fecha_str = row["fecha_feriado"].strftime("%Y-%m-%d")
                feriado = {
                    "idFeriado": row["idFeriado"],
                    "fecha_feriado": fecha_str,
                    "nombre_feriado": row["nombre_feriado"],
                    "tipo_feriado": row["tipo_feriado"],
                    "es_medio_dia": row["es_medio_dia"],
                    "_saveStatus": "saved"
                }
                feriados.append(feriado)
            return feriados

        except Exception as ex:
            return {"error": f"No se pudo obtener feriados en servicio: {str(ex)}"}
        
    @staticmethod
    def get_feriados_formateados_service(db):
        try:
            data = FeriadoRepository.getFeriados(db)
            feriados = []
            for row in data:
                fecha_str = row["fecha_feriado"].strftime("%Y-%m-%d")
                fecha_formateada = fecha_str[5:]
                feriado = {
                    "idFeriado": row["idFeriado"],
                    "fecha_feriado": fecha_formateada,
                    "nombre_feriado": row["nombre_feriado"],
                    "tipo_feriado": row["tipo_feriado"],
                    "es_medio_dia": row["es_medio_dia"],
                }
                feriados.append(feriado)
            return feriados

        except Exception as ex:
            return {"error": f"No se pudo obtener feriados en servicio: {str(ex)}"}
    
    @staticmethod
    def get_fechas_de_feriados_formateados_service(db):
        try:
            data = FeriadoRepository.getFeriados_dia_completo(db)
            
            return [
                row["fecha_feriado"].strftime("%m-%d")
                for row in data
                if row["fecha_feriado"] is not None
            ]

        except Exception as ex:
            return {"error": f"No se pudo obtener feriados en servicio: {str(ex)}"}
    
    @staticmethod
    def getFeriados_medio_dia_formateados_service(db):
        try:
            data = FeriadoRepository.getFeriados_medio_dia(db)
            
            return [
                row["fecha_feriado"].strftime("%m-%d")
                for row in data
                if row["fecha_feriado"] is not None
            ]

        except Exception as ex:
            return {"error": f"No se pudo obtener feriados en servicio: {str(ex)}"}
    
    @staticmethod
    def getFeriadoById_service(db, idFeriado):
        try:
            data = FeriadoRepository.getFeriadoById(db, idFeriado)
            feriado = {
                "idFeriado": data["idFeriado"],
                "fecha_feriado": data["fecha_feriado"],
                "nombre_feriado": data["nombre_feriado"],
                "tipo_feriado": data["tipo_feriado"],
                "es_medio_dia": data["es_medio_dia"],
            }
            
            return feriado

        except Exception as ex:
            return {"error": f"No se pudo obtener feriados en servicio: {str(ex)}"}
            
    @staticmethod
    def createFeriado_service(db, data):
        try:
            fecha_feriado = data.get("fecha_feriado")
            nombre_feriado = data.get("nombre_feriado")
            tipo_feriado = data.get("tipo_feriado")
            es_medio_dia = data.get("es_medio_dia")
            
            required_fields = {
                "fecha_feriado": fecha_feriado, 
                "nombre_feriado": nombre_feriado, 
                "tipo_feriado": tipo_feriado, 
                "es_medio_dia": es_medio_dia, 
            }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            resultado = FeriadoRepository.createFeriado(db, fecha_feriado, nombre_feriado, tipo_feriado, es_medio_dia)

            if resultado.get("success"):
                Feriado_Service.refrescar_cache_feriados(db)

            return {
                "resultado": resultado,
                "mensaje": "Creado con éxito",
            }
        
        except Exception as ex:
            return {"error": f"No se pudo crear la línea en el servicio. {str(ex)}"}
        
    @staticmethod
    def updateFeriado_service(db, data):
        try:
            idFeriado = data.get("idFeriado")
            fecha_feriado = data.get("fecha_feriado")
            nombre_feriado = data.get("nombre_feriado")
            tipo_feriado = data.get("tipo_feriado")
            es_medio_dia = data.get("es_medio_dia")

            required_fields = {
                "idFeriado": idFeriado, 
                "fecha_feriado": fecha_feriado, 
                "nombre_feriado": nombre_feriado, 
                "tipo_feriado": tipo_feriado, 
                "es_medio_dia": es_medio_dia, 
            }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            resultado = FeriadoRepository.updateFeriado(db, idFeriado, fecha_feriado, nombre_feriado, tipo_feriado, es_medio_dia)

            if resultado.get("success"):
                Feriado_Service.refrescar_cache_feriados(db)

            return {
                "resultado": resultado,
                "mensaje": "Actualizado con éxito",
            }
        
        except Exception as ex:
            return {"error": f"No se pudo modificar la línea. {str(ex)}"}
        
    @staticmethod
    def deleteFeriado_service(db, data):
        try:
            idFeriado = data.get("idFeriado")
            
            if not idFeriado:
                return {"error": "ID del feriado es requerido."}
            
            resultado = FeriadoRepository.deleteFeriado(db, idFeriado)

            if resultado.get("success"):
                Feriado_Service.refrescar_cache_feriados(db)

            return {
                "resultado": resultado,
                "mensaje": "Eliminado con éxito",
            }
        
        except Exception as ex:
            return {"error": f"No se pudo eliminar la línea. {ex}"}
        
    @staticmethod
    def refrescar_cache_feriados(db):
        current_app.config["FERIADOS_GT"] = set(
            Feriado_Service.get_fechas_de_feriados_formateados_service(db)
        )
        current_app.config["FERIADOS_MEDIO_DIA"] = set(
            Feriado_Service.getFeriados_medio_dia_formateados_service(db)
        )