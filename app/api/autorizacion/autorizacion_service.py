from datetime import datetime
import traceback

import pytz

from app.api.autorizacion.autorizacion_repository import AutorizacionRepository
from app.api.departamento.departamento_service import Departamento_Service
from app.api.usuario.usuario_service import Usuario_Service

class Autorizacion_Service():
    @staticmethod
    def getAutorizaciones_service(db):
        try:
            data = AutorizacionRepository.getAutorizaciones(db)
            autorizaciones = []
            for row in data:
                autorizacion = {
                    "idAutorizacion": row["idAutorizacion"],
                    "idEmpleado": row["idEmpleado"],
                    "fecha_registro": row["fecha_registro"],
                    "horas_autorizadas": row["horas_autorizadas"],
                    "autorizado_horas_extra": row["autorizado_horas_extra"],
                    "observacion_autorizacion": row["observacion_autorizacion"],
                    "fecha_autorizacion": row["fecha_autorizacion"],
                    "idUsuario_autorizacion": row["idUsuario_autorizacion"],
                }
                
                autorizaciones.append(autorizacion)
            return autorizaciones

        except Exception as ex:
            return {"error": f"No se pudo obtener autorizacion en el servicio: {str(ex)}"}
    
    @staticmethod
    def get_autorizaciones_lista_service(db):
        try:
            data = AutorizacionRepository.get_autorizaciones_lista(db)
            autorizaciones = []
            for row in data:
                fecha_registro = row["fecha_registro"].strftime("%d/%m/%Y")
                fecha_autorizacion = row["fecha_autorizacion"].strftime("%d/%m/%Y %H:%M") if row["fecha_autorizacion"] is not None else None
                autorizacion = {
                    "idAutorizacion": row["idAutorizacion"],
                    "idEmpleado": row["idEmpleado"],
                    "badgeNumber": row["badgeNumber"],
                    "nombre_completo": row["nombre_completo"],
                    "fecha_registro": fecha_registro,
                    "horas_autorizadas": row["horas_autorizadas"],
                    "autorizado_horas_extra": row["autorizado_horas_extra"],
                    "observacion_autorizacion": row["observacion_autorizacion"],
                    "fecha_autorizacion": fecha_autorizacion,
                    "nombre_usuario": row["nombre_usuario"],
                }
                
                autorizaciones.append(autorizacion)
            return autorizaciones

        except Exception as ex:
            return {"error": f"No se pudo obtener autorizacion en el servicio: {str(ex)}"}
    
    @staticmethod
    def getAutorizacionesByEmpleado_service(db, idEmpleado):
        try:
            data = AutorizacionRepository.getAutorizacionByEmpleado(db, idEmpleado)
            autorizaciones = []
            for row in data:
                autorizacion = {
                    "idAutorizacion": row["idAutorizacion"],
                    "idEmpleado": row["idEmpleado"],
                    "fecha_registro": row["fecha_registro"],
                    "horas_autorizadas": row["horas_autorizadas"],
                    "autorizado_horas_extra": row["autorizado_horas_extra"],
                    "observacion_autorizacion": row["observacion_autorizacion"],
                    "fecha_autorizacion": row["fecha_autorizacion"],
                    "idUsuario_autorizacion": row["idUsuario_autorizacion"],
                }
                autorizaciones.append(autorizacion)
            return autorizaciones

        except Exception as ex:
            return {"error": f"No se pudo obtener autorizacion en el servicio: {str(ex)}"}
   
    @staticmethod
    def get_autorizacion_by_id_service(db, idAutorizacion):
        try:
            data = AutorizacionRepository.get_autorizacion_by_id(db, idAutorizacion)
            autorizacion = {
                "idAutorizacion": data["idAutorizacion"],
                "idEmpleado": data["idEmpleado"],
                "fecha_registro": data["fecha_registro"],
                "horas_autorizadas": data["horas_autorizadas"],
                "autorizado_horas_extra": data["autorizado_horas_extra"],
                "observacion_autorizacion": data["observacion_autorizacion"],
                "fecha_autorizacion": data["fecha_autorizacion"],
                "idUsuario_autorizacion": data["idUsuario_autorizacion"],
            }

            return autorizacion

        except Exception as ex:
            return {"error": f"No se pudo obtener autorizacion en el servicio: {str(ex)}"}
    
    @staticmethod
    def get_detalles_autorizaciones_service(db, from_date, to_date, idDepartamento):
        try:
            data = AutorizacionRepository.get_detalles_autorizaciones(db, from_date, to_date, idDepartamento)
            autorizaciones = []
            
            for row in data:   
                fecha_registro = row["fecha_registro"].strftime("%Y-%m-%d")
                fecha_autorizacion = row["fecha_autorizacion"].strftime("%d/%m/%Y %H:%m") if row["fecha_autorizacion"] is not None else None
                autorizacion = {
                    "idEmpleado": row["idEmpleado"], 
                    "idRegistro": row["idRegistro"], 
                    "nombre_completo": row["nombre_completo"], 
                    "fecha_registro": fecha_registro, 
                    "hora_entrada": str(row["hora_entrada"]) if row["hora_entrada"] is not None else None, 
                    "hora_entrada_digitada": str(row["hora_entrada_digitada"]) if row["hora_entrada_digitada"] is not None else None, 
                    "hora_entrada_marcaje": str(row["hora_entrada_marcaje"]) if row["hora_entrada_marcaje"] is not None else None, 
                    "hora_entrada_garita": str(row["hora_entrada_garita"]) if row["hora_entrada_garita"] is not None else None, 
                    "hora_salida": str(row["hora_salida"]) if row["hora_salida"] is not None else None, 
                    "hora_salida_digitada": str(row["hora_salida_digitada"]) if row["hora_salida_digitada"] is not None else None, 
                    "hora_salida_marcaje": str(row["hora_salida_marcaje"]) if row["hora_salida_marcaje"] is not None else None, 
                    "hora_salida_garita": str(row["hora_salida_garita"]) if row["hora_salida_garita"] is not None else None, 
                    "horas_temprano": row["horas_temprano"], 
                    "horas_tarde": row["horas_tarde"], 
                    "total_horas": row["total_horas"], 
                    "total_digitado": row["total_digitado"], 
                    "diferencia": row["diferencia"], 
                    "total_horas_autorizables": row["total_horas_autorizables"], 
                    "horas_autorizadas": row["horas_autorizadas"], 
                    "autorizado_horas_extra": row["autorizado_horas_extra"], 
                    "observacion_autorizacion": row["observacion_autorizacion"], 
                    "idUsuario_autorizacion": row["idUsuario_autorizacion"], 
                    "fecha_autorizacion": fecha_autorizacion, 
                }

                if autorizacion["total_horas_autorizables"] is not None and autorizacion["horas_autorizadas"] is not None:
                    autorizacion["pendiente_de_autorizar"] = int(autorizacion["total_horas_autorizables"] - int(autorizacion["horas_autorizadas"]))
                if autorizacion["horas_autorizadas"] is None:
                    autorizacion["pendiente_de_autorizar"] = int(autorizacion["total_horas_autorizables"])

                if autorizacion["autorizado_horas_extra"] == 0 and autorizacion["idUsuario_autorizacion"] == None:
                    autorizacion["_saveStatus"] = "pending"
                if autorizacion["autorizado_horas_extra"] == 1 or autorizacion["autorizado_horas_extra"] == True: 
                    autorizacion["_saveStatus"] = "authorized"
                if (autorizacion["autorizado_horas_extra"] == 0 or autorizacion["autorizado_horas_extra"] == False) and autorizacion["idUsuario_autorizacion"] is not None: 
                    autorizacion["_saveStatus"] = "unauthorized"

                if (autorizacion["horas_autorizadas"] is None):
                    autorizacion["tipo_autorizacion"] = ""
                elif(autorizacion["horas_autorizadas"] == autorizacion["total_horas"]): 
                    autorizacion["tipo_autorizacion"] = "reloj"
                elif(autorizacion["horas_autorizadas"] == autorizacion["total_digitado"]): 
                    autorizacion["tipo_autorizacion"] = "digitado"
                elif(
                    autorizacion["horas_autorizadas"] != autorizacion["total_horas"] 
                    and autorizacion["horas_autorizadas"] != autorizacion["total_digitado"]
                ): 
                    autorizacion["tipo_autorizacion"] = "parcial"
                else:
                    autorizacion["tipo_autorizacion"] = ""


                autorizacion["hora_entrada_reloj"] = autorizacion["hora_entrada_marcaje"] if autorizacion["hora_entrada_marcaje"] is not None else autorizacion["hora_entrada_garita"]
                autorizacion["hora_salida_reloj"] = autorizacion["hora_salida_marcaje"] if autorizacion["hora_salida_marcaje"] is not None else autorizacion["hora_salida_garita"]
                
                autorizaciones.append(autorizacion)

            return autorizaciones

        except Exception as ex:
            return {"error": f"No se pudo obtener autorizacion en el servicio: {str(ex)}"}

    @staticmethod
    def get_autorizaciones_por_empleado_service(db, idEmpleado, from_date, to_date):
        try:
            data = AutorizacionRepository.get_autorizaciones_por_empleado(db, idEmpleado, from_date, to_date)

            registros = []

            for row in data:
                registro = {
                    "fecha_registro": row["fecha_registro"].strftime("%d/%m/%Y"),
                    "idEmpleado": row["idEmpleado"],
                    "nombre_completo": row["nombre_completo"],
                    "horario": row["horario"],
                    "hora_simple": row["hora_simple"],
                    "hora_doble": row["hora_doble"],
                    "total_horas": row["total_horas"],
                    "horas_autorizadas": row["horas_autorizadas"],
                }
                registros.append(registro)
            
            return registros

        except Exception as ex:
            raise Exception(f"No se puede obtener registros desde el servicio: {str(ex)}")
            
    @staticmethod
    def guardar_autorizacion_service(db, data):
        try:
            idEmpleado = data.get("idEmpleado")
            fecha_registro = data.get("fecha_registro")
            horas_autorizadas = data.get("horas_autorizadas")
            autorizado_horas_extra = data.get("autorizado_horas_extra")
            observacion_autorizacion = data.get("observacion_autorizacion")
            fecha_autorizacion = data.get("fecha_autorizacion")
            idUsuario_autorizacion = data.get("idUsuario_autorizacion")
            
            required_fields = {
                "idEmpleado": idEmpleado, 
                "fecha_registro": fecha_registro, 
                "horas_autorizadas": horas_autorizadas, 
                "autorizado_horas_extra": autorizado_horas_extra, 
                "observacion_autorizacion": observacion_autorizacion, 
                "fecha_autorizacion": fecha_autorizacion, 
                "idUsuario_autorizacion": idUsuario_autorizacion,
            }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return AutorizacionRepository.guardar_autorizacion(
                db,
                idEmpleado,
                fecha_registro,
                horas_autorizadas,
                autorizado_horas_extra,
                observacion_autorizacion,
                fecha_autorizacion,
                idUsuario_autorizacion,
            )
        
        except Exception as ex:
            return {"error": f"No se pudo crear el autorizacion. {ex}"}
        
    @staticmethod
    def get_registros_con_horas_extra(db, fecha_registro, idDeparment):
        try:
            data = Autorizacion_Service.get_detalles_autorizaciones_service(db, fecha_registro, fecha_registro, idDeparment)

            registros_autorizados = []
            for row in data:
                total_horas = row.get("total_horas") or 0
                diferencia = row.get("diferencia")

                if diferencia is None:
                    continue

                if(
                    total_horas > 0 and diferencia <= 0
                ):
                    registro = {
                        "idEmpleado": row["idEmpleado"],
                        "idRegistro": row["idRegistro"],
                        "nombre_completo": row["nombre_completo"],
                        "fecha_registro": row["fecha_registro"],
                        "hora_entrada": row["hora_entrada"],
                        "hora_entrada_digitada": row["hora_entrada_digitada"],
                        "hora_entrada_marcaje": row["hora_entrada_marcaje"],
                        "hora_salida": row["hora_salida"],
                        "hora_salida_digitada": row["hora_salida_digitada"],
                        "hora_salida_marcaje": row["hora_salida_marcaje"],
                        "horas_temprano": row["horas_temprano"],
                        "horas_tarde": row["horas_tarde"],
                        "total_horas": row["total_horas"],
                        "total_digitado": row["total_digitado"],
                        "diferencia": row["diferencia"],
                        "total_horas_autorizables": row["total_horas_autorizables"],
                        "horas_autorizadas": row["horas_autorizadas"],
                        "autorizado_horas_extra": row["autorizado_horas_extra"],
                        "observacion_autorizacion": row["observacion_autorizacion"],
                        "idUsuario_autorizacion": row["idUsuario_autorizacion"],
                        "fecha_autorizacion": row["fecha_autorizacion"],
                    }
                    
                    registros_autorizados.append(registro)

            return registros_autorizados

        except Exception as ex:
            return {"error": f"No se pudo obtener registros con horas extra y sin diferencia en el servicio: {str(ex)}"}

    @staticmethod
    def create_autorizacion_automatica(db, fecha_registro, idDeparment):
        try:
            data = Autorizacion_Service.get_registros_con_horas_extra(db, fecha_registro, idDeparment)
            tz = pytz.timezone("America/Guatemala")
            fecha_actual = datetime.now(tz)
            autorizaciones_realizadas = 0

            if data is None or data == []:
                return autorizaciones_realizadas            

            for row in data:
                dataRegistro = {
                    "idEmpleado": row["idEmpleado"], 
                    "fecha_registro": fecha_registro, 
                    "horas_autorizadas": row["total_horas"], 
                    "autorizado_horas_extra": 1, 
                    "observacion_autorizacion": "Autorizado automáticamente por el sistema", 
                    "fecha_autorizacion": fecha_actual, 
                    "idUsuario_autorizacion": 0, 
                    "idRegistro": row["idRegistro"]
                }
                Autorizacion_Service.guardar_autorizacion_service(db, dataRegistro)
                autorizaciones_realizadas += 1
            
            return autorizaciones_realizadas

        except Exception as ex:
            traceback.print_exc()
            raise


    @staticmethod
    def get_detalles_autorizaciones_reporte_service(db, from_date, to_date, idDepartamento):
        try:
            data = AutorizacionRepository.get_detalles_autorizaciones_reporte(db, from_date, to_date, idDepartamento)
            autorizaciones = []
            
            for row in data:   
                fecha_registro = row["fecha_registro"].strftime("%Y-%m-%d")
                autorizacion = {
                    "badgeNumber": row["badgeNumber"], 
                    "idEmpleado": row["idEmpleado"], 
                    "idRegistro": row["idRegistro"], 
                    "nombre_completo": row["nombre_completo"], 
                    "fecha_registro": fecha_registro, 
                    "hora_entrada": str(row["hora_entrada"]) if row["hora_entrada"] is not None else None, 
                    "hora_entrada_digitada": str(row["hora_entrada_digitada"]) if row["hora_entrada_digitada"] is not None else None, 
                    "hora_entrada_marcaje": str(row["hora_entrada_marcaje"]) if row["hora_entrada_marcaje"] is not None else None, 
                    "hora_entrada_garita": str(row["hora_entrada_garita"]) if row["hora_entrada_garita"] is not None else None, 
                    "hora_salida": str(row["hora_salida"]) if row["hora_salida"] is not None else None, 
                    "hora_salida_digitada": str(row["hora_salida_digitada"]) if row["hora_salida_digitada"] is not None else None, 
                    "hora_salida_marcaje": str(row["hora_salida_marcaje"]) if row["hora_salida_marcaje"] is not None else None, 
                    "hora_salida_garita": str(row["hora_salida_garita"]) if row["hora_salida_garita"] is not None else None, 
                    "horas_temprano": row["horas_temprano"], 
                    "horas_tarde": row["horas_tarde"], 
                    "total_horas": row["total_horas"], 
                    "total_digitado": row["total_digitado"], 
                    "diferencia": row["diferencia"], 
                    "total_horas_autorizables": row["total_horas_autorizables"], 
                    "horas_autorizadas": row["horas_autorizadas"], 
                    "autorizado_horas_extra": row["autorizado_horas_extra"], 
                    "observacion_autorizacion": row["observacion_autorizacion"], 
                    "idUsuario_autorizacion": row["idUsuario_autorizacion"], 
                    "fecha_autorizacion": row["fecha_autorizacion"], 
                }

                if autorizacion["idUsuario_autorizacion"] is not None:
                    usuario = Usuario_Service.getUsuarioById_service(db, autorizacion["idUsuario_autorizacion"])
                else:
                    usuario = None

                autorizacion["nombreUsuario"] = usuario["nombre_usuario"] if usuario is not None else ""

                autorizacion["hora_entrada_reloj"] = autorizacion["hora_entrada_marcaje"] if autorizacion["hora_entrada_marcaje"] is not None else autorizacion["hora_entrada_garita"]
                autorizacion["hora_salida_reloj"] = autorizacion["hora_salida_marcaje"] if autorizacion["hora_salida_marcaje"] is not None else autorizacion["hora_salida_garita"]
                
                autorizaciones.append(autorizacion)

            
            departamento = Departamento_Service.getDepartamentoById_service(db, idDepartamento)
            encabezado = {
                "nombreDepartamento": departamento["nombre_departamento"],
                "from_date": from_date,
                "to_date": to_date,
            }

            return (encabezado, autorizaciones)

        except Exception as ex:
            raise Exception (f"No se pudo obtener autorizacion en el servicio: {str(ex)}")
    
    @staticmethod
    def get_detalles_pendientes_reporte_service(db, from_date, to_date, idDepartamento):
        try:
            data = AutorizacionRepository.get_detalles_pendientes_reporte(db, from_date, to_date, idDepartamento)
            autorizaciones = []
            
            for row in data:   
                existe_autorizacion = AutorizacionRepository.exist_autorizacion(db, row["idEmpleado"], row["fecha_registro"].strftime("%Y-%m-%d"))

                if existe_autorizacion is not None:
                    continue
                
                fecha_registro = row["fecha_registro"].strftime("%Y-%m-%d")
                autorizacion = {
                    "badgeNumber": row["badgeNumber"], 
                    "idEmpleado": row["idEmpleado"], 
                    "idRegistro": row["idRegistro"], 
                    "nombre_completo": row["nombre_completo"], 
                    "fecha_registro": fecha_registro, 
                    "diferencia": row["diferencia"], 
                }


                autorizaciones.append(autorizacion)
            
            departamento = Departamento_Service.getDepartamentoById_service(db, idDepartamento)
            encabezado = {
                "nombreDepartamento": departamento["nombre_departamento"],
                "from_date": from_date,
                "to_date": to_date,
            }

            return (encabezado, autorizaciones)

        except Exception as ex:
            raise Exception (f"No se pudo obtener autorizacion en el servicio: {str(ex)}")
    
    @staticmethod
    def get_resumen_horas_autorizadas_reporte_service(db, from_date, to_date, idDepartamento):
        try:
            data = AutorizacionRepository.get_resumen_horas_autorizadas_reporte(db, from_date, to_date, idDepartamento)
            autorizaciones = []
            
            for row in data:   
                autorizacion = {
                    "idEmpleado": row["idEmpleado"], 
                    "nombre_completo": row["nombre_completo"], 
                    "suma_horas_autorizadas": row["suma_horas_autorizadas"], 
                }

                autorizaciones.append(autorizacion)
            
            departamento = Departamento_Service.getDepartamentoById_service(db, idDepartamento)
            encabezado = {
                "nombreDepartamento": departamento["nombre_departamento"],
                "from_date": from_date,
                "to_date": to_date,
            }

            return (encabezado, autorizaciones)

        except Exception as ex:
            raise Exception (f"No se pudo obtener autorizacion en el servicio: {str(ex)}")
    
    @staticmethod
    def get_horas_autorizadas_por_empleado_linea_fecha_service(db, from_date, to_date, idDepartamento):
        try:
            data = AutorizacionRepository.get_horas_autorizadas_por_empleado_linea_fecha(db, from_date, to_date, idDepartamento)
            autorizaciones = {}
            
            for row in data:   

                idEmpleado = row["idEmpleado"]

                if idEmpleado not in autorizaciones:
                    autorizaciones[idEmpleado] = {
                        "idEmpleado": idEmpleado,
                        "nombre_completo": row["nombre_completo"],
                        "centro_de_costo": row["nombre_centro"],
                        "fechas": {}
                    } 

                autorizaciones[idEmpleado]["fechas"][row["fecha_registro"].strftime("%Y-%m-%d")] = {
                    "horas": float(row["horas_autorizadas"]),
                    "linea": row["nombre_linea"]
                }

            
            autorizacionesList = list(autorizaciones.values())

            departamento = Departamento_Service.getDepartamentoById_service(db, idDepartamento)
            encabezado = {
                "nombreDepartamento": departamento["nombre_departamento"],
                "from_date": from_date,
                "to_date": to_date,
            }

            return (encabezado, autorizacionesList)

        except Exception as ex:
            raise Exception (f"No se pudo obtener autorizacion en el servicio: {str(ex)}")
    
    @staticmethod
    def get_horas_autorizadas_por_empleado_linea_service(db, from_date, to_date, idDepartamento):
        try:
            data = AutorizacionRepository.get_horas_autorizadas_por_empleado_linea(db, from_date, to_date, idDepartamento)
            autorizaciones = {}
            
            for row in data:   

                idEmpleado = row["idEmpleado"]

                if idEmpleado not in autorizaciones:
                    autorizaciones[idEmpleado] = {
                        "idEmpleado": idEmpleado,
                        "nombre_completo": row["nombre_completo"],
                        "centro_de_costo": row["nombre_centro"],
                        "lineas": {}
                    } 

                if row["nombre_linea"] not in autorizaciones[idEmpleado]["lineas"]:
                    autorizaciones[idEmpleado]["lineas"][row["nombre_linea"]] = {
                        "linea": row["nombre_linea"],
                        "horas": float(row["horas_autorizadas_linea"])
                    }
                else:
                    autorizaciones[idEmpleado]["lineas"][row["nombre_linea"]]["horas"] += float(row["horas_autorizadas_linea"])

                # autorizaciones[idEmpleado]["lineas"][row["nombre_linea"]] = {
                #     "linea": row["nombre_linea"],
                #     "horas": float(row["horas_autorizadas_linea"])
                # }
            
            autorizacionesList = list(autorizaciones.values())
            
            departamento = Departamento_Service.getDepartamentoById_service(db, idDepartamento)
            encabezado = {
                "idDepartamento": idDepartamento,
                "nombreDepartamento": departamento["nombre_departamento"],
                "from_date": from_date,
                "to_date": to_date,
            }

            return (encabezado, autorizacionesList)

        except Exception as ex:
            raise Exception (f"No se pudo obtener autorizacion en el servicio: {str(ex)}")
    
    # Primera parte del reporte resumen_horas_autorizadas_lineas_general.xlsm 
    @staticmethod
    def get_resumen_horas_autorizadas_centros_de_costo_service(db, from_date, to_date, idDepartamento):
        try:
            data = AutorizacionRepository.get_resumen_horas_autorizadas_centros_de_costo(db, from_date, to_date, idDepartamento)
            autorizaciones = []
            
            for row in data:   
                autorizacion = {
                    "nombre_centro": row["nombre_centro"],
                    "horas_centro_costo": row["horas_centro_costo"],
                    "horas_linea": row["horas_linea"],
                    "diferencia": row["diferencia"],
                }

                autorizaciones.append(autorizacion)
            
            departamento = Departamento_Service.getDepartamentoById_service(db, idDepartamento)
            encabezado = {
                "idDepartamento": idDepartamento,
                "nombreDepartamento": departamento["nombre_departamento"],
                "from_date": from_date,
                "to_date": to_date,
            }

            return (encabezado, autorizaciones)

        except Exception as ex:
            raise Exception (f"No se pudo obtener autorizacion en el servicio: {str(ex)}")

    # Segunda parte del reporte resumen_horas_autorizadas_lineas_general.xlsm 
    @staticmethod        
    def get_resumen_horas_autorizadas_centros_asignados_service(db, from_date, to_date, idDepartamento):
        try:
            data = AutorizacionRepository.get_resumen_horas_autorizadas_centros_asignados(db, from_date, to_date, idDepartamento)
            autorizaciones = {}
            
            for row in data:   

                nombre_centro = row["nombre_centro"]

                if nombre_centro not in autorizaciones:
                    autorizaciones[nombre_centro] = {
                        "nombre_centro": row["nombre_centro"],
                        "lineas": {}
                    } 

                if row["nombre_linea"] not in autorizaciones[nombre_centro]["lineas"]:
                    autorizaciones[nombre_centro]["lineas"][row["nombre_linea"]] = {
                        "linea": row["nombre_linea"],
                        "horas": float(row["horas_autorizadas_linea"])
                    }
                else:
                    autorizaciones[nombre_centro]["lineas"][row["nombre_linea"]]["horas"] += float(row["horas_autorizadas_linea"])
            
            autorizacionesList = list(autorizaciones.values())
            
            departamento = Departamento_Service.getDepartamentoById_service(db, idDepartamento)
            encabezado = {
                "idDepartamento": idDepartamento,
                "nombreDepartamento": departamento["nombre_departamento"],
                "from_date": from_date,
                "to_date": to_date,
            }

            return (encabezado, autorizacionesList)

        except Exception as ex:
            raise Exception (f"No se pudo obtener autorizacion en el servicio: {str(ex)}")
    
    # Segunda parte del reporte resumen_horas_autorizadas_lineas_general.xlsm 
    @staticmethod        
    def get_resumen_horas_autorizadas_lineas_asignados_service(db, from_date, to_date, idDepartamento):
        try:
            data = AutorizacionRepository.get_resumen_horas_autorizadas_lineas_asignados(db, from_date, to_date, idDepartamento)
            autorizaciones = {}
            
            for row in data:   

                nombre_linea = row["nombre_linea"]

                if nombre_linea not in autorizaciones:
                    autorizaciones[nombre_linea] = {
                        "nombre_linea": row["nombre_linea"],
                        "centros": {}
                    } 

                if row["nombre_centro"] not in autorizaciones[nombre_linea]["centros"]:
                    autorizaciones[nombre_linea]["centros"][row["nombre_centro"]] = {
                        "centro": row["nombre_centro"],
                        "horas": float(row["horas_autorizadas_centro"])
                    }
                else:
                    autorizaciones[nombre_linea]["centros"][row["nombre_centro"]]["horas"] += float(row["horas_autorizadas_centro"])
            
            autorizacionesList = list(autorizaciones.values())
            
            departamento = Departamento_Service.getDepartamentoById_service(db, idDepartamento)
            encabezado = {
                "idDepartamento": idDepartamento,
                "nombreDepartamento": departamento["nombre_departamento"],
                "from_date": from_date,
                "to_date": to_date,
            }

            return (encabezado, autorizacionesList)

        except Exception as ex:
            raise Exception (f"No se pudo obtener autorizacion en el servicio: {str(ex)}")
        
     # Cuarta parte del reporte resumen_horas_autorizadas_lineas_general.xlsm 
    @staticmethod
    def get_resumen_horas_autorizadas_lineas_service(db, from_date, to_date, idDepartamento):
        try:
            data = AutorizacionRepository.get_resumen_horas_autorizadas_lineas(db, from_date, to_date, idDepartamento)
            autorizaciones = []
            
            for row in data:   
                autorizacion = {
                    "nombre_linea": row["nombre_linea"],
                    "horas_autorizadas": row["horas_autorizadas"],
                }

                autorizaciones.append(autorizacion)
            
            departamento = Departamento_Service.getDepartamentoById_service(db, idDepartamento)
            encabezado = {
                "idDepartamento": idDepartamento,
                "nombreDepartamento": departamento["nombre_departamento"],
                "from_date": from_date,
                "to_date": to_date,
            }

            return (encabezado, autorizaciones)

        except Exception as ex:
            raise Exception (f"No se pudo obtener autorizacion en el servicio: {str(ex)}")

    @staticmethod
    def create_autorizacion_service(db, data):
        try:
            idEmpleado = data.get("idEmpleado")
            fecha_registro = data.get("fecha_registro")
            horas_autorizadas = data.get("horas_autorizadas")
            autorizado_horas_extra = data.get("autorizado_horas_extra")
            observacion_autorizacion = data.get("observacion_autorizacion")
            fecha_autorizacion = data.get("fecha_autorizacion")
            idUsuario_autorizacion = data.get("idUsuario_autorizacion")

            autorizacion_db = AutorizacionRepository.exist_autorizacion(db, idEmpleado, fecha_registro)

            if autorizacion_db:
                if int(autorizacion_db["existe"]) == 1:
                    return {
                        "error": f"Ya existe una autorización para el empleado {idEmpleado} en dicha fecha {fecha_registro}"
                    }

            required_fields = {
                "idEmpleado": idEmpleado,
                "fecha_registro": fecha_registro,
                "horas_autorizadas": horas_autorizadas,
                "autorizado_horas_extra": autorizado_horas_extra,
                "observacion_autorizacion": observacion_autorizacion,
                "fecha_autorizacion": fecha_autorizacion,
                "idUsuario_autorizacion": idUsuario_autorizacion,
            }
        
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return AutorizacionRepository.create_autorizacion(db, idEmpleado, fecha_registro, horas_autorizadas, autorizado_horas_extra, observacion_autorizacion, fecha_autorizacion, idUsuario_autorizacion)
        
        except Exception as ex:
            raise Exception(f"No se pudo crear autorizacion de horas extra en servicio: {str(ex)}") 
    
    @staticmethod
    def update_autorizacion_service(db, data):
        try:
            idAutorizacion = data.get("idAutorizacion")
            fecha_registro = data.get("fecha_registro")
            horas_autorizadas = data.get("horas_autorizadas")
            observacion_autorizacion = data.get("observacion_autorizacion")

            autorizacion_db = AutorizacionRepository.get_autorizacion_by_id(db, idAutorizacion)
            
            idEmpleado = autorizacion_db["idEmpleado"]
            autorizado_horas_extra = autorizacion_db["autorizado_horas_extra"]
            fecha_autorizacion = autorizacion_db["fecha_autorizacion"]
            idUsuario_autorizacion = autorizacion_db["idUsuario_autorizacion"]

            autorizacion_db = AutorizacionRepository.exist_autorizacion(db, idEmpleado, fecha_registro)

            if autorizacion_db:
                if int(autorizacion_db["existe"]) == 1 and int(autorizacion_db["idAutorizacion"]) != int(idAutorizacion):
                    return {
                        "error": f"Ya existe una autorización para el empleado {idEmpleado} en dicha fecha {fecha_registro}"
                    }
            
            required_fields = {
                "idAutorizacion": idAutorizacion,
                "idEmpleado": idEmpleado,
                "fecha_registro": fecha_registro,
                "horas_autorizadas": horas_autorizadas,
                "autorizado_horas_extra": autorizado_horas_extra,
                "observacion_autorizacion": observacion_autorizacion,
                "fecha_autorizacion": fecha_autorizacion,
                "idUsuario_autorizacion": idUsuario_autorizacion,
            }
        
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return AutorizacionRepository.update_autorizacion(
                db, 
                idAutorizacion, 
                idEmpleado, 
                fecha_registro, 
                horas_autorizadas, 
                autorizado_horas_extra, 
                observacion_autorizacion, 
                fecha_autorizacion, 
                idUsuario_autorizacion
            )
        
        except Exception as ex:
            raise Exception(f"No se pudo actualizar autorizacion de horas extra en servicio: {str(ex)}") 

    @staticmethod
    def delete_autorizacion_service(db, data):
        try:
            idAutorizacion = data.get("idAutorizacion")
            
            if not idAutorizacion:
                return {"error": "ID de la autorización es requerido."}
            
            return AutorizacionRepository.delete_autorizacion(db, idAutorizacion)
        
        except Exception as ex:
            return {"error": f"No se pudo eliminar la autorización en el servicio. {str(ex)}"}