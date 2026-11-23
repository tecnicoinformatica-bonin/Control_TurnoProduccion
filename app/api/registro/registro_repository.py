from datetime import datetime

import MySQLdb
from flask_login import current_user
import pytz

from app.extensions.slugify import Slugify

class RegistroRepository:
    @staticmethod
    def getRegistroById(db, id):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT *
            FROM turnos_registro
            WHERE idRegistro = %s
            """

            cursor.execute(query, (id,))
            registro = cursor.fetchone()

            return registro
        
        except Exception as ex:
            return {"error": f"No se pudo obtener el registro en el repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def get_registro_with_autorizacion(db, idEmpleado, fecha):
        cursor = None

        try:
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT 
                tr.idRegistro, 
                tr.fecha_inicio,
                te.idEmpleado,
                CONCAT_WS(' ',
                    te.firstName,
                    te.secondName,
                    te.lastName,
                    te.lastName2 
                ) AS nombre_completo,
                tcdc.nombre_centro as centro_de_costo,
                tl.nombre_linea as linea,
                tp.nombre_proceso as proceso,
                th.hora_inicio AS hora_inicio_turno,
                th.hora_fin AS hora_fin_turno,
                tr.hora_inicio AS hora_inicio_digitada,
                tr.hora_fin AS hora_fin_digitada,
                COALESCE(tmi.entrada_area, tmi.entrada_garita) AS hora_inicio_reloj,
                COALESCE(tmi.salida_area, tmi.salida_garita ) AS hora_fin_reloj,
                tr.diferencia_horas AS total_horas_digitadas,
                tmi.total_horas AS total_horas_reloj,
                (tmi.total_horas - COALESCE(tr.diferencia_horas, 0)) AS diferencia_horas
            FROM 
                turnos_registro tr
            LEFT JOIN 
                turnos_empleado te 
                ON tr.idEmpleado = te.idEmpleado
            LEFT JOIN
                turnos_centro_de_costo tcdc 
                ON tr.idCentro = tcdc.idCentro 
            LEFT JOIN 
                turnos_linea tl 
                ON tr.idLinea = tl.idLinea 
            LEFT JOIN 
                turnos_proceso tp 
                ON tr.idProceso = tp.idProceso 
            LEFT JOIN 
                turnos_marcaje_importado tmi 
                ON tr.idEmpleado = tmi.idEmpleado
                AND tr.fecha_inicio = tmi.fecha
            LEFT JOIN 
                turnos_turno tt 
                ON te.idEmpleado = tt.idEmpleado
                AND tt.fecha_fin IS NULL
            LEFT JOIN 
                turnos_horario th 
                ON tt.idHorario = th.idHorario 
            WHERE 
                tr.idEmpleado = %s
                AND tr.fecha_inicio = %s
            """

            cursor.execute(query, (idEmpleado, fecha,))

            return cursor.fetchone()
        
        except Exception as ex:
            raise Exception(f"No se pudo obtener el registro en el repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def getRegistrosByProgramacion(db, idProgramacion):
        cursor = None

        try:
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT 
                tr.*,
                CONCAT_WS(' ',
                    te.firstName,
                    te.secondName,
                    te.lastName,
                    te.lastName2
                ) AS nombreEmpleado,
                tcdc.nombreCentro,
                tl.nameLinea AS nombreLinea,
                tp.proceso AS nombreProceso
            FROM turnos_registro tr
            INNER JOIN 
                turnos_empleado te 
                ON te.idEmpleado = tr.idEmpleado 
            LEFT JOIN 
                turnos_centro_de_costo tcdc 
                ON tcdc.idCentro = tr.idCentro
            LEFT JOIN 
                turnos_linea tl 
                ON tl.idLinea = tr.idLinea 
            LEFT JOIN 
                turnos_proceso tp 
                ON tp.idProceso = tr.idProceso 
            WHERE idProgramacion = %s
            ORDER BY tcdc.nombreCentro 
            """

            cursor.execute(query, (idProgramacion,))
            registros = cursor.fetchall()

            return registros
        
        except Exception as ex:
            return {"error": f"No se puede encontrar por idProgramacion en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def getRegistroLastModification(db, idProgramacion):
        cursor = None

        try:
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT r.ultima_modificacion, u.nombre AS nombreUsuarioModificacion
            FROM turnos_registro r
            LEFT JOIN turnos_usuario u
                ON r.usuario_modificacion = u.idUsuario
            WHERE 
                r.ultima_modificacion IS NOT NULL 
                AND r.idProgramacion = %s
            ORDER BY r.ultima_modificacion DESC
            LIMIT 1;
            """

            cursor.execute(query, (idProgramacion,))
            registros = cursor.fetchone()

            return registros
        
        except Exception as ex:
            return {"error": f"No se puede encontrar por idProgramacion en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def getRegistroByEmpleado(db, idEmpleado):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT *
            FROM turnos_registro
            WHERE idEmpleado = %s
            """

            cursor.execute(query, (idEmpleado,))
            registros = cursor.fetchall()

            return registros
        
        except Exception as ex:
            return {"error": f"No se puede encontrar por idEmpleado en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def getRegistroByEmpleadoAndProgramacion(db, idEmpleado, idProgramacion):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT *
            FROM turnos_registro
            WHERE idEmpleado = %s AND idProgramacion = %s
            """

            cursor.execute(query, (idEmpleado, idProgramacion,))
            registro = cursor.fetchone()

            return registro
        
        except Exception as ex:
            return {"error": f"No se puede encontrar por Empleado y Programación en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def getRegistroByBadgeNumber(db, badgeNumber):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT *
            FROM turnos_registro
            WHERE badgeNumber = %s
            """

            cursor.execute(query, (badgeNumber,))
            registros = cursor.fetchall()

            return registros
        
        except Exception as ex:
            return {"error": f"No se puede encontrar por badgeNumber en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def getRegistroByBadgeNumberAndProgramacion(db, badgeNumber, idProgramacion):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT *
            FROM turnos_registro
            WHERE badgeNumber = %s AND idProgramacion = %s
            """

            cursor.execute(query, (badgeNumber, idProgramacion,))
            registro = cursor.fetchone()

            return registro
        
        except Exception as ex:
            return {"error": f"No se puede encontrar por BadgeNumber y Programación en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def getRegistroByLinea(db, idLinea):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT *
            FROM turnos_registro
            WHERE idLinea = %s
            """

            cursor.execute(query, (idLinea,))
            registros = cursor.fetchall()

            return registros
        
        except Exception as ex:
            return {"error": f"No se puede encontrar por idLinea en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def getRegistroByLineaAndProgramacion(db, idLinea, idProgramacion):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT *
            FROM turnos_registro
            WHERE idLinea = %s AND idProgramacion = %s
            """

            cursor.execute(query, (idLinea, idProgramacion,))
            registros = cursor.fetchall()

            return registros
        
        except Exception as ex:
            return {"error": f"No se puede encontrar por Línea y Programación en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
   
    @staticmethod
    def getRegistroByProceso(db, idProceso):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT *
            FROM turnos_registro
            WHERE idProceso = %s
            """

            cursor.execute(query, (idProceso,))
            registros = cursor.fetchall()

            return registros
        
        except Exception as ex:
            return {"error": f"No se puede encontrar por idProceso en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def getRegistroByProcesoAndProgramacion(db, idProceso, idProgramacion):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT *
            FROM turnos_registro
            WHERE idProceso = %s AND idProgramacion = %s
            """

            cursor.execute(query, (idProceso, idProgramacion,))
            registros = cursor.fetchall()

            return registros
        
        except Exception as ex:
            return {"error": f"No se puede encontrar por Proceso y Programación en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def getRegistroByCentro(db, idCentro):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT *
            FROM turnos_registro
            WHERE idCentro = %s
            """

            cursor.execute(query, (idCentro,))
            registros = cursor.fetchall()

            return registros
        
        except Exception as ex:
            return {"error": f"No se puede encontrar por centro en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def getRegistroByCentroAndProgramacion(db, idCentro, idProgramacion):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT *
            FROM turnos_registro
            WHERE idCentro = %s AND idProgramacion = %s
            """

            cursor.execute(query, (idCentro, idProgramacion,))
            registros = cursor.fetchall()

            return registros
        
        except Exception as ex:
            return {"error": f"No se puede encontrar por Centro y Programación en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def getCount_aplica_cena_porProgramacion(db, idProgramacion):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT COUNT(aplica_cena) as Cuenta_si_cena
            FROM turnos_registro
            WHERE aplica_cena = 1 AND idProgramacion = %s
            """

            cursor.execute(query, (idProgramacion,))
            conteo = cursor.fetchone()

            return conteo
        
        except Exception as ex:
            return {"error": f"No se puede realizar conteo de cenas con costo en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def getCount_no_aplica_cena_porProgramacion(db, idProgramacion):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT COUNT(aplica_cena)
            FROM turnos_registro
            WHERE aplica_cena = 0 AND idProgramacion = %s
            """

            cursor.execute(query, (idProgramacion,))
            conteo = cursor.fetchone()

            return conteo
        
        except Exception as ex:
            return {"error": f"No se puede realizar conteo de cenas sin costo en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def getCount_aplica_almuerzo_porProgramacion(db, idProgramacion):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT COUNT(aplica_almuerzo)
            FROM turnos_registro
            WHERE aplica_almuerzo = 1 AND idProgramacion = %s
            """

            cursor.execute(query, (idProgramacion,))
            conteo = cursor.fetchone()

            return conteo
        
        except Exception as ex:
            return {"error": f"No se puede realizar conteo de almuerzos sin costo en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def getCount_aplica_transporte_porProgramacion(db, idProgramacion):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT COUNT(aplica_transporte)
            FROM turnos_registro
            WHERE aplica_transporte = 1 AND idProgramacion = %s
            """

            cursor.execute(query, (idProgramacion,))
            conteo = cursor.fetchone()

            return conteo
        
        except Exception as ex:
            return {"error": f"No se puede realizar conteo de aplica transporte en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def getRegistros(db):
        cursor = None
        
        try: 
            cursor = db.connection.cursor()

            query = """
            SELECT * 
            FROM turnos_registro
            """
            cursor.execute(query)

            registros = cursor.fetchall()

            return registros
        
        except Exception as ex:
            return {"error": f"No se pueden listar los registros en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def createRegistro(db, idRegistro, idProgramacion, idEmpleado, hora_inicio, hora_fin, idLinea, idProceso, aplica_almuerzo, aplica_cena, aplica_transporte, observacion_transporte, fecha, idCentro, badgeNumber, cena_con_costo):
        cursor = None

        try:
            data = RegistroRepository.getRegistroByEmpleadoAndProgramacion(db, idEmpleado, idProgramacion)
            
            if data:
                return {
                    "error": f"El registro para el Usuario ya existe en la programación."
                }

            cursor = db.connection.cursor()
            
            query = """
                INSERT INTO turnos_registro(idRegistro, idProgramacion, idEmpleado, hora_inicio, hora_fin, idLinea, idProceso, aplica_almuerzo, aplica_cena, aplica_transporte, observacion_transporte, fecha, idCentro, badgeNumber, cena_con_costo)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """
            cursor.execute(query, (idRegistro, idProgramacion, idEmpleado, hora_inicio, hora_fin, idLinea, idProceso, aplica_almuerzo, aplica_cena, aplica_transporte, observacion_transporte, fecha, idCentro, badgeNumber, cena_con_costo,))
            
            db.connection.commit()

            newRegistro = {
                "idRegistro": cursor.lastrowid, 
                "idProgramacion": idProgramacion,
                "idEmpleado": idEmpleado,
                "hora_inicio": hora_inicio,
                "hora_fin": hora_fin,
                "idLinea": idLinea,
                "idProceso": idProceso,
                "aplica_almuerzo": aplica_almuerzo,
                "aplica_cena": aplica_cena,
                "aplica_transporte": aplica_transporte,
                "observacion_transporte": observacion_transporte,
                "fecha": fecha,
                "idCentro": idCentro,
                "badgeNumber": badgeNumber,
                "cena_con_costo": cena_con_costo,
            }

            return {
                "idRegistro": cursor.lastrowid,
                "idProgramacion": idProgramacion,
                "idEmpleado": idEmpleado,
                "hora_inicio": hora_inicio,
                "hora_fin": hora_fin,
                "idLinea": idLinea,
                "idProceso": idProceso,
                "aplica_almuerzo": aplica_almuerzo,
                "aplica_cena": aplica_cena,
                "aplica_transporte": aplica_transporte,
                "observacion_transporte": observacion_transporte,
                "fecha": fecha,
                "idCentro": idCentro,
                "badgeNumber": badgeNumber,
                "cena_con_costo": cena_con_costo,
                "_isNew": False
            }
        
        except Exception as ex:
            db.connection.rollback()
            
            return {"error": f"No se pudo crear registro en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def createRegistroAutomatico(
        db, 
        idProgramacion, 
        idEmpleado, 
        hora_inicio, 
        hora_fin, 
        idLinea, 
        idProceso, 
        aplica_almuerzo, 
        aplica_cena, 
        cena_con_costo, 
        fecha, 
        idCentro, 
        badgeNumber, 
        diferencia_horas
    ):
        cursor = None

        try:
            data = RegistroRepository.getRegistroByEmpleadoAndProgramacion(db, idEmpleado, idProgramacion)
            
            if data:
                return {
                    "error": f"El registro para el Usuario ya existe en la programación."
                }

            cursor = db.connection.cursor()
            
            query = """
                INSERT INTO turnos_registro(
                    idProgramacion, 
                    idEmpleado, 
                    hora_inicio, 
                    hora_fin, 
                    idLinea, 
                    idProceso, 
                    aplica_almuerzo, 
                    aplica_cena, 
                    cena_con_costo, 
                    fecha, 
                    idCentro, 
                    badgeNumber, 
                    diferencia_horas
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """
            cursor.execute(query, (idProgramacion, idEmpleado, hora_inicio, hora_fin, idLinea, idProceso, aplica_almuerzo, aplica_cena, cena_con_costo, fecha, idCentro, badgeNumber, diferencia_horas,))
            
            db.connection.commit()

            newRegistro = {
                "idRegistro": cursor.lastrowid, 
                "idProgramacion": idProgramacion,
                "idEmpleado": idEmpleado,
                "hora_inicio": hora_inicio,
                "hora_fin": hora_fin,
                "fecha": fecha,
                "idCentro": idCentro,
                "idLinea": idLinea,
                "idProceso": idProceso,
                "aplica_almuerzo": aplica_almuerzo,
                "aplica_cena": aplica_cena,
                "cena_con_costo": cena_con_costo,
                "badgeNumber": badgeNumber,
                "diferencia_horas": diferencia_horas,
            }

            return newRegistro
        
        except Exception as ex:
            db.connection.rollback()
            
            raise Exception (f"No se pudo crear registro en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def updateRegistro(db, 
        idRegistro, 
        idEmpleado, 
        hora_inicio, 
        hora_fin, 
        idLinea, 
        idProceso, 
        aplica_almuerzo, 
        aplica_cena, 
        aplica_transporte, 
        observacion_transporte, 
        fecha, 
        idCentro, 
        badgeNumber, 
        cena_con_costo,
        ultima_modificacion,
        usuario_modificacion,
        diferencia_horas
    ):
        cursor = None

        try: 
            cursor = db.connection.cursor()
            
            query = """
                UPDATE turnos_registro 
                SET 
                    idEmpleado = %s, 
                    hora_inicio = %s, 
                    hora_fin = %s, 
                    idLinea = %s, 
                    idProceso = %s, 
                    aplica_almuerzo = %s, 
                    aplica_cena = %s, 
                    aplica_transporte = %s, 
                    observacion_transporte = %s, 
                    fecha = %s, 
                    idCentro = %s, 
                    badgeNumber = %s, 
                    cena_con_costo = %s, 
                    ultima_modificacion = %s, 
                    usuario_modificacion = %s,
                    diferencia_horas = %s
                WHERE idRegistro = %s
                """
           
            
            cursor.execute(query, (
                idEmpleado, 
                hora_inicio, 
                hora_fin, 
                idLinea, 
                idProceso, 
                aplica_almuerzo, 
                aplica_cena, 
                aplica_transporte, 
                observacion_transporte, 
                fecha, 
                idCentro, 
                badgeNumber, 
                cena_con_costo, 
                ultima_modificacion, 
                usuario_modificacion,
                diferencia_horas,
                idRegistro,
            ))
            
            db.connection.commit()

            editedRegistro = {
                "success": True,
                "idEmpleado": idEmpleado,
                "idRegistro": idRegistro,
                "hora_inicio": hora_inicio,
                "hora_fin": hora_fin,
                "idLinea": idLinea,
                "idProceso": idProceso,
                "aplica_almuerzo": aplica_almuerzo,
                "aplica_cena": aplica_cena,
                "aplica_transporte": aplica_transporte,
                "observacion_transporte": observacion_transporte,          
                "fecha": fecha,
                "idCentro": idCentro,
                "badgeNumber": badgeNumber,
                "cena_con_costo": cena_con_costo,
                "diferencia_horas": diferencia_horas,
                "ultima_modificacion": ultima_modificacion,
                "usuario_modificacion": usuario_modificacion
            }

            return editedRegistro

        except Exception as ex:
            db.connection.rollback()
                        
            raise Exception (f"No se pudo modificar registro en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()
        
    @staticmethod
    def deleteRegistro(db, idRegistro):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            DELETE FROM turnos_registro
            WHERE idRegistro = %s
            """

            cursor.execute(query, (idRegistro,))
            db.connection.commit()
            
            return {"mensaje": "Registro eliminado."}
        
        except Exception as ex:
            db.connection.rollback()
            print(ex)
            return {"error": f"No se pudo eliminar registro en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()