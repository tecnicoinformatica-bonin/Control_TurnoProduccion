from datetime import datetime

from app.api.calendario_feriados.calendario_feriados_service import Feriado_Service
from app.api.centro_de_costo.centro_de_costo_service import Centro_de_costo_Service
from app.api.departamento.departamento_service import Departamento_Service
from app.api.empleado.empleado_service import Empleado_Service
from app.api.linea.linea_repository import LineaRepository
from app.api.linea.linea_service import Linea_Service
from app.api.proceso.proceso_service import Proceso_Service
from app.api.programacion.programacion_repository import ProgramacionRepository
from app.api.registro.registro_repository import RegistroRepository
from app.api.usuario.usuario_repository import UsuarioRepository
from app.api.usuario.usuario_service import Usuario_Service
from app.api.usuario_departamento.usuario_departamento_service import Usuario_Departamento_Service

from app.extensions.calcular_diferencia_horas import calcular_diferencia_horas
from app.extensions.slugify import Slugify
from app.extensions.beneficios import *

class Programacion_Service():
    @staticmethod
    def getProgramaciones_service(db):
        try:
            data = ProgramacionRepository.getProgramaciones(db)
            programaciones = []
            for row in data:
                programacion = {
                    "idProgramacion": row[0], 
                    "fecha": row[1], 
                    "idDepartamento": row[2],
                    "elaborado_por": row[3], 
                    "fecha_creacion": row[4], 
                    "estado": row[5], 
                    "fecha_cierre": row[6],
                    "cerrado_por": row[7], 
                    "fecha_reapertura": row[8],
                    "reabierto_por": row[9],
                    "motivo_reapertura": row[10],
                    "verificado_por": row[11],
                }
                programaciones.append(programacion)
            return programaciones

        except Exception as ex:
            return {"error": f"No se pudieron obtener las programaciones en el servicio: {str(ex)}"}

    @staticmethod
    def get_programaciones_details_service(db):
        try:
            data = ProgramacionRepository.get_programaciones_details(db)
            programaciones = []
            for row in data:
                fecha = row["fecha"].strftime("%Y-%m-%d")
                fecha_creacion = row["fecha_creacion"].strftime("%d/%m/%Y %H:%M") if row["fecha_creacion"] is not None else None
                fecha_cierre = row["fecha_cierre"].strftime("%d/%m/%Y %H:%M") if row["fecha_cierre"] is not None else None
                fecha_reapertura = row["fecha_reapertura"].strftime("%d/%m/%Y %H:%M") if row["fecha_reapertura"] is not None else None

                programacion = {
                    "idProgramacion": row["idProgramacion"],
                    "idDepartamento": row["idDepartamento"],
                    "fecha": fecha,
                    "departamento": row["departamento"],
                    "elaborado_por": row["elaborado_por"],
                    "fecha_creacion": fecha_creacion,
                    "estado": row["estado"],
                    "fecha_cierre": fecha_cierre,
                    "cerrado_por": row["cerrado_por"],
                    "fecha_reapertura": fecha_reapertura,
                    "reabierto_por": row["reabierto_por"],
                    "motivo_reapertura": row["motivo_reapertura"],
                    "verificado_por": row["verificado_por"],
                }
                programaciones.append(programacion)
            return programaciones

        except Exception as ex:
            raise Exception(f"No se pudieron obtener las programaciones en el servicio: {str(ex)}")
    
    @staticmethod
    def getCountsByLine_service(db, idProgramacion, idDepartamento):
        try:
            data = ProgramacionRepository.getCountsByLine(db, idProgramacion, idDepartamento)
            detalles_linea = []
            for row in data:
                detalle = {
                    "idLinea": row["idLinea"],
                    "nameLinea": row["nameLinea"],
                    "total_linea": row["total_linea"],
                    "minimo_requerido": row["minimo_requerido"],
                    "diferencia": row["diferencia"],
                }
                detalles_linea.append(detalle)
            return detalles_linea

        except Exception as ex:
            return {"error": f"No se pudieron obtener las programaciones en el servicio: {str(ex)}"}
    
    @staticmethod
    def getProgramacionByDateAndIdDepartment_service(db, fecha, idDepartamento):
        try:
            data = ProgramacionRepository.getProgramacionByDateAndIdDepartment(db, fecha, idDepartamento)
            programacion = {
                "idProgramacion": data[0], 
                "fecha": data[1], 
                "idDepartamento": data[2],
                "elaborado_por": data[3], 
                "fecha_creacion": data[4], 
                "estado": data[5], 
                "fecha_cierre": data[6],
                "cerrado_por": data[7], 
                "fecha_reapertura": data[8],
                "reabierto_por": data[9],
                "motivo_reapertura": data[10],  
                "verificado_por": data[11],  
            }

            return programacion

        except Exception as ex:
            return {"error": f"No se pudieron obtener las programaciones en el servicio: {str(ex)}"}
    
    @staticmethod
    def getProgramacionByIdProgramacion_service(db, idProgramacion):
        try:
            data = ProgramacionRepository.getProgramacionById(db, idProgramacion)
            programacion = {
                "idProgramacion": data[0], 
                "fecha": data[1], 
                "idDepartamento": data[2],
                "elaborado_por": data[3], 
                "fecha_creacion": data[4], 
                "estado": data[5], 
                "fecha_cierre": data[6],
                "cerrado_por": data[7], 
                "fecha_reapertura": data[8],
                "reabierto_por": data[9],
                "motivo_reapertura": data[10],  
                "verificado_por": data[11],  
            }

            return programacion

        except Exception as ex:
            return {"error": f"No se pudieron obtener las programaciones en el servicio: {str(ex)}"}
    
    @staticmethod
    def getDetallesProgramacionByIdProgramacion_service(db, idProgramacion):
        try:
            dataProgramacion = ProgramacionRepository.getProgramacionById(db, idProgramacion)
            dataDepartamento = Departamento_Service.getDepartamentos_service(db)
            dataUsuario = Usuario_Service.getUsuarios_service(db)

            programacion = {
                "idProgramacion": dataProgramacion[0], 
                "fecha": dataProgramacion[1], 
                "idDepartamento": dataProgramacion[2],
                "elaborado_por": dataProgramacion[3], 
                "fecha_creacion": dataProgramacion[4], 
                "estado": dataProgramacion[5], 
                "fecha_cierre": dataProgramacion[6],
                "cerrado_por": dataProgramacion[7], 
                "fecha_reapertura": dataProgramacion[8],
                "reabierto_por": dataProgramacion[9],
                "motivo_reapertura": dataProgramacion[10],  
                "verificado_por": dataProgramacion[11],
            }

            [_, month, day] = str(programacion["fecha"]).split("-")

            es_feriado = (
                f"{month}-{day}"
                in current_app.config.get("FERIADOS_GT", set())
            )

            programacion["esFeriado"] = "SÍ" if es_feriado else "NO"

            for row in dataDepartamento:
                if row["idDepartamento"] == programacion["idDepartamento"]:
                    programacion["nombreDepartamento"] = row["name"]

            for row in dataUsuario:
                if row["idUsuario"] == programacion["elaborado_por"]:
                    programacion["nombre_elaborado_por"] = row["nombre"]

                if row["idUsuario"] == programacion["cerrado_por"]:
                    programacion["nombre_cerrado_por"] = row["nombre"]

                if row["idUsuario"] == programacion["reabierto_por"]:
                    programacion["nombre_reabierto_por"] = row["nombre"]

            return programacion

        except Exception as ex:
            return {"error": f"No se pudieron obtener las programaciones en el servicio: {str(ex)}"}
    
    @staticmethod
    def getProgramacionesActivas_service(db):
        try:
            data = ProgramacionRepository.getProgramacionesActivas(db)
            programaciones = []
            for row in data:
                fecha = row["fecha"].strftime("%Y-%m-%d")
                fecha_creacion = row["fecha_creacion"].strftime("%d/%m/%Y %H:%M") if row["fecha_creacion"] is not None else None
                fecha_cierre = row["fecha_cierre"].strftime("%d/%m/%Y %H:%M") if row["fecha_cierre"] is not None else None
                fecha_reapertura = row["fecha_reapertura"].strftime("%d/%m/%Y %H:%M") if row["fecha_reapertura"] is not None else None
                programacion = {
                    "idProgramacion": row["idProgramacion"],
                    "fecha": fecha,
                    "idDepartamento": row["idDepartamento"],
                    "elaborado_por": row["elaborado_por"],
                    "fecha_creacion": fecha_creacion,
                    "estado": row["estado"],
                    "fecha_cierre": fecha_cierre,
                    "cerrado_por": row["cerrado_por"],
                    "fecha_reapertura": fecha_reapertura,
                    "reabierto_por": row["reabierto_por"],
                    "motivo_reapertura": row["motivo_reapertura"],
                    "verificado_por": row["verificado_por"],
                }
                programaciones.append(programacion)
            return programaciones

        except Exception as ex:
            return {"error": f"No se pudieron obtener las programaciones en BORRADOR desde el servicio: {str(ex)}"}
    
    @staticmethod
    def getProgramacionesByIdDepartments_service(db, idUsuario):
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

            data = ProgramacionRepository.getProgramacionesByIdDepartments(db, ids_Department)
            programaciones = []
            for row in data:
                fecha = row["fecha"].strftime("%Y-%m-%d")
                fecha_creacion = row["fecha_creacion"].strftime("%d/%m/%Y %H:%M") if row["fecha_creacion"] is not None else None
                fecha_cierre = row["fecha_cierre"].strftime("%d/%m/%Y %H:%M") if row["fecha_cierre"] is not None else None
                fecha_reapertura = row["fecha_reapertura"].strftime("%d/%m/%Y %H:%M") if row["fecha_reapertura"] is not None else None
                programacion = {
                    "idProgramacion": row["idProgramacion"],
                    "fecha": fecha,
                    "idDepartamento": row["idDepartamento"],
                    "elaborado_por": row["elaborado_por"],
                    "fecha_creacion": fecha_creacion,
                    "estado": row["estado"],
                    "fecha_cierre": fecha_cierre,
                    "cerrado_por": row["cerrado_por"],
                    "fecha_reapertura": fecha_reapertura,
                    "reabierto_por": row["reabierto_por"],
                    "motivo_reapertura": row["motivo_reapertura"],
                    "verificado_por": row["verificado_por"],
                }
                programaciones.append(programacion)
            return programaciones

        except Exception as ex:
            return {"error": f"No se pudieron obtener las programaciones en BORRADOR desde el servicio: {str(ex)}"}
    
    @staticmethod
    def getProgramacionesActivasByIdDepartments_service(db, idUsuario):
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

            data = ProgramacionRepository.getProgramacionesActivasByIdDepartments(db, ids_Department)
            programaciones = []
            for row in data:
                fecha = row["fecha"].strftime("%Y-%m-%d")
                fecha_creacion = row["fecha_creacion"].strftime("%d/%m/%Y %H:%M") if row["fecha_creacion"] is not None else None
                fecha_cierre = row["fecha_cierre"].strftime("%d/%m/%Y %H:M") if row["fecha_cierre"] is not None else None
                fecha_reapertura = row["fecha_reapertura"].strftime("%d/%m/%Y %H:%M") if row["fecha_reapertura"] is not None else None
                programacion = {
                    "idProgramacion": row["idProgramacion"],
                    "fecha": fecha,
                    "idDepartamento": row["idDepartamento"],
                    "elaborado_por": row["elaborado_por"],
                    "fecha_creacion": fecha_creacion,
                    "estado": row["estado"],
                    "fecha_cierre": fecha_cierre,
                    "cerrado_por": row["cerrado_por"],
                    "fecha_reapertura": fecha_reapertura,
                    "reabierto_por": row["reabierto_por"],
                    "motivo_reapertura": row["motivo_reapertura"],
                    "verificado_por": row["verificado_por"],
                }
                programaciones.append(programacion)
            return programaciones

        except Exception as ex:
            return {"error": f"No se pudieron obtener las programaciones en BORRADOR desde el servicio: {str(ex)}"}
    
    @staticmethod
    def getProgramacionesCerradas_service(db):
        try:
            data = ProgramacionRepository.getProgramacionesCerradas(db)
            programaciones = []
            for row in data:
                fecha = row["fecha"].strftime("%Y-%m-%d")
                fecha_creacion = row["fecha_creacion"].strftime("%d/%m/%Y %H:%M") if row["fecha_creacion"] is not None else None
                fecha_cierre = row["fecha_cierre"].strftime("%d/%m/%Y %H:%M") if row["fecha_cierre"] is not None else None
                fecha_reapertura = row["fecha_reapertura"].strftime("%d/%m/%Y %H:%M") if row["fecha_reapertura"] is not None else None
                programacion = {
                    "idProgramacion": row["idProgramacion"],
                    "fecha": fecha,
                    "idDepartamento": row["idDepartamento"],
                    "elaborado_por": row["elaborado_por"],
                    "fecha_creacion": fecha_creacion,
                    "estado": row["estado"],
                    "fecha_cierre": fecha_cierre,
                    "cerrado_por": row["cerrado_por"],
                    "fecha_reapertura": fecha_reapertura,
                    "reabierto_por": row["reabierto_por"],
                    "motivo_reapertura": row["motivo_reapertura"],
                    "verificado_por": row["verificado_por"],
                }
                programaciones.append(programacion)
            return programaciones

        except Exception as ex:
            return {"error": f"No se pudieron obtener las programaciones en BORRADOR desde el servicio: {str(ex)}"}
   
    @staticmethod
    def getProgramacionesCerradasByIdDepartments_service(db, idUsuario, fecha_actual):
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

            data = ProgramacionRepository.getProgramacionesCerradasByIdDepartments(db, ids_Department, fecha_actual)
            programaciones = []
            for row in data:
                fecha = row["fecha"].strftime("%Y-%m-%d")
                fecha_creacion = row["fecha_creacion"].strftime("%d/%m/%Y %H:%M") if row["fecha_creacion"] is not None else None
                fecha_cierre = row["fecha_cierre"].strftime("%d/%m/%Y %H:%M") if row["fecha_cierre"] is not None else None
                fecha_reapertura = row["fecha_reapertura"].strftime("%d/%m/%Y %H:%M") if row["fecha_reapertura"] is not None else None
                programacion = {
                    "idProgramacion": row["idProgramacion"],
                    "fecha": fecha,
                    "idDepartamento": row["idDepartamento"],
                    "elaborado_por": row["elaborado_por"],
                    "fecha_creacion": fecha_creacion,
                    "estado": row["estado"],
                    "fecha_cierre": fecha_cierre,
                    "cerrado_por": row["cerrado_por"],
                    "fecha_reapertura": fecha_reapertura,
                    "reabierto_por": row["reabierto_por"],
                    "motivo_reapertura": row["motivo_reapertura"],
                    "verificado_por": row["verificado_por"],
                }
                programaciones.append(programacion)
            return programaciones

        except Exception as ex:
            return {"error": f"No se pudieron obtener las programaciones CERRADAS desde el servicio: {str(ex)}"}

    @staticmethod
    def get_filtros_programacion_service(db, idDepartamento):
        try:
            estados = [
                "Editando",
                "Error",
                "Guardado",
                "Sin asignación"
            ]
            empleados = Empleado_Service.get_filter_empleados_by_department_service(db, idDepartamento)
            centros_de_costo = Centro_de_costo_Service.getCentros_de_costoByDepartment_service(db, idDepartamento)
            lineas = Linea_Service.getLineasByDepartment_service(db, idDepartamento)
            procesos = Proceso_Service.getProcesosByDepartment_service(db, idDepartamento)
            usuarios = Usuario_Service.get_usuarios_by_department_assigned_service(db, idDepartamento)
            
            return {
                "estados": estados,
                "empleados": empleados,
                "centros_de_costo": centros_de_costo,
                "lineas": lineas,
                "procesos": procesos,
                "usuarios": usuarios,
            }

        except Exception as ex:
            raise Exception(f"No se pudieron obtener los datos de los filtros en el servicio: {str(ex)}")

    @staticmethod
    def createProgramacion_service(db, data):
        try:
            fecha = data.get("fecha")
            idDepartamento = data.get("idDepartamento")
            elaborado_por = data.get("elaborado_por")
            fecha_creacion = datetime.now()
            estado = "BORRADOR"


            required_fields = {
                    "fecha": fecha, 
                    "idDepartamento": idDepartamento,
                    "fecha_creacion": fecha_creacion, 
                }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return ProgramacionRepository.createProgramacion(db, fecha, idDepartamento, elaborado_por, fecha_creacion, estado)
        
        except Exception as ex:
            return {"error": f"No se pudo crear el programacion. {str(ex)}"}
    
    @staticmethod
    def createProgramacionAutomatica_service(db, data):
        try:
            fecha = data.get("fecha")
            elaborado_por = data.get("elaborado_por")
            estado = "BORRADOR"
            current_time = datetime.now().date()
            departamentos_aplica_horas_extra = Departamento_Service.getDepartamentos_aplica_horas_extra_service(db)

            required_fields = {
                    "fecha": fecha,  
                }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}

            for depto in departamentos_aplica_horas_extra:
                existsProgramacion = ProgramacionRepository.getProgramacionByDateAndIdDepartment(db, fecha, depto['idDepartamento'])

                if existsProgramacion:
                    continue

                ProgramacionRepository.createProgramacion(db, fecha, depto['idDepartamento'], elaborado_por, current_time, estado)

            return {"mensaje": "Reportes creados correctamente."}
            
        except Exception as ex:
            return {"error": f"No se pudo crear la programación. {str(ex)}"}
    
    @staticmethod
    def crearProgramacionPorDepartamentosUsuario(db, data):
        try:
            fecha = data.get("fecha")
            departamentos = data.get("departamentos")
            elaborado_por = data.get("elaborado_por")
            fecha_creacion = data.get("fecha_creacion")

            estado = "BORRADOR"
            current_time = datetime.now().date()

            if not fecha:
                return {"error": "La fecha es obligatoria"}
            
            if not departamentos:
                return {"error": "Debe seleccionar al menos un departamento"}
            
            creados = 0
            
            for idDepartamento in departamentos:
                existsProgramacion = (
                    ProgramacionRepository
                        .getProgramacionByDateAndIdDepartment(
                            db, 
                            fecha, 
                            idDepartamento
                        )
                )
                        
                if existsProgramacion:
                    continue
                
                idProgramacion = ProgramacionRepository.createProgramacion(
                    db, 
                    fecha, 
                    idDepartamento,
                    elaborado_por, 
                    fecha_creacion, 
                    estado
                )

                empleados = Empleado_Service.getActiveEmpleadosByDepartment_service(db, idDepartamento)

                for e in empleados:
                    if e["idLinea"] is not None and (e["idProceso"] is not None):
                        if e["hora_fin"] is not None:
                            if str(e["hora_inicio"]) == "18:00:00" and str(e["hora_fin"]) == "1:00:00":
                                hora_fin = "6:00:00"
                            else:
                                hora_fin = e["hora_fin"]

                        beneficios = calcular_beneficios(
                            fecha,
                            e["hora_inicio"],
                            hora_fin
                        )

                        aplica_almuerzo = beneficios["aplica_almuerzo"] if beneficios else False
                        aplica_cena = beneficios["aplica_cena"] if beneficios else False
                        cena_con_costo = beneficios["cena_con_costo"] if beneficios else False

                        diferencia_horas = calcular_diferencia_horas(fecha, e["hora_inicio"], e["hora_fin"], e["hora_inicio"], hora_fin)
                    else:
                        aplica_almuerzo = False
                        aplica_cena = False
                        cena_con_costo = False
                        diferencia_horas = 0
                        e["hora_inicio"] = None
                        hora_fin = None

                    RegistroRepository.createRegistroAutomatico(db, idProgramacion, e["idEmpleado"], e["hora_inicio"], hora_fin, e["idLinea"], e["idProceso"], aplica_almuerzo, aplica_cena, cena_con_costo, fecha, e["idCentro"], e["badgeNumber"], diferencia_horas)

                creados += 1    
                
            return {"mensaje": f"Se crearon {creados} programaciones correctamente"}
            
        except Exception as ex:
            return {"error": f"No se pudo crear la(s) programación(es). {str(ex)}"}
        
    @staticmethod
    def cerrarProgramacion_service(db, data):
        try:

            idProgramacion = data.get("idProgramacion")
            elaborado_por = data.get("elaborado_por")
            estado = "CERRADO"
            fecha_cierre = datetime.now()
            cerrado_por = data.get("cerrado_por")

            programacion = ProgramacionRepository.getProgramacionById(db, idProgramacion)

            if programacion[5] == "CERRADO":
                return { "error": "La programación ya está cerrada." }

            required_fields = {
                    "idProgramacion": idProgramacion, 
                    "elaborado_por": elaborado_por,
                    "estado": estado,
                    "fecha_cierre": fecha_cierre,
                    "cerrado_por": cerrado_por,
                }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return ProgramacionRepository.cerrarProgramacion(db, idProgramacion, elaborado_por, estado, fecha_cierre, cerrado_por)
        
        except Exception as ex:
            return {"error": f"No se pudo cerrar la programación. {str(ex)}"}
        
    @staticmethod
    def cerrarProgramacionById_service(db, data):
        try:

            fecha = data.get("fecha")
            idDepartamento = data.get("idDepartamento")
            elaborado_por = data.get("elaborado_por")
            estado = "CERRADO"
            fecha_cierre = datetime.now()
            cerrado_por = data.get("cerrado_por")

            required_fields = {
                    "fecha": fecha, 
                    "idDepartamento": idDepartamento,
                    "elaborado_por": elaborado_por,
                    "estado": estado,
                    "fecha_cierre": fecha_cierre,
                    "cerrado_por": cerrado_por,
                }
                        
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return ProgramacionRepository.cerrarProgramacion(db, fecha, idDepartamento, elaborado_por, estado, fecha_cierre, cerrado_por)
        
        except Exception as ex:
            return {"error": f"No se pudo cerrar la programación. {str(ex)}"}
        
    @staticmethod
    def reOpenProgramacion_service(db, data):
        try:

            fecha = data.get("fecha")
            idDepartamento = data.get("idDepartamento")
            estado = "BORRADOR"
            fecha_reapertura = datetime.now()
            reabierto_por = data.get("reabierto_por")
            motivo_reapertura = data.get("motivo_reapertura")

            programacion = ProgramacionRepository.getProgramacionByDateAndIdDepartment(db, fecha, idDepartamento)

            if programacion[5] == "BORRADOR":
                return { "error": "La programación ya está en borrador." }

            required_fields = {
                    "fecha": fecha, 
                    "idDepartamento": idDepartamento,
                    "estado": estado,
                    "fecha_reapertura": fecha_reapertura,
                    "reabierto_por": reabierto_por,
                    "motivo_reapertura": motivo_reapertura,
                }
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return ProgramacionRepository.reOpenProgramacion(db, fecha, idDepartamento, estado, fecha_reapertura, reabierto_por, motivo_reapertura)
        
        except Exception as ex:
            return {"error": f"No se pudo reabrir la programación en el servicio: {str(ex)}"}
        
    @staticmethod
    def deleteProgramacion_service(db, data):
        try:
            idProgramacion = data.get("idProgramacion")
            
            if not idProgramacion:
                return {"error": "ID del programacion es requerido."}
            
            return ProgramacionRepository.deleteProgramacion(db, idProgramacion)
        
        except Exception as ex:
            return {"error": f"No se pudo eliminar el programacion. {str(ex)}"}
    
    @staticmethod
    def cerrar_programaciones_vencidas_service(db):
        return ProgramacionRepository.cerrar_programaciones_vencidas(db)
    
    @staticmethod
    def confirmar_verificacion_programacion_service(db, data):
        try:

            idProgramacion = data.get("idProgramacion")
            verificado_por = data.get("verificado_por")
            
            required_fields = {
                    "idProgramacion": idProgramacion, 
                    "verificado_por": verificado_por,
                }
            
            programacion = Programacion_Service.getProgramacionByIdProgramacion_service(db, idProgramacion)

            if programacion["estado"] == "CERRADO":
                return {"error": "Programación ya está cerrada."}
            
            missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

            if missing_fields:
                return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
            
            return ProgramacionRepository.confirmar_verificacion_programacion(db, idProgramacion, verificado_por)
        
        except Exception as ex:
            return {"error": f"No se pudo cerrar la programación. {str(ex)}"}