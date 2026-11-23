import MySQLdb

from app.extensions.slugify import Slugify

class AutorizacionRepository:
    @staticmethod
    def get_autorizacion_by_id(db, id):
        cursor = None

        try:
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT *
            FROM turnos_autorizacion_horas
            WHERE idAutorizacion = %s
            """

            cursor.execute(query, (id,))
            autorizacion = cursor.fetchone()

            return autorizacion
        
        except Exception as ex:
            return {"error": f"No se pudo obtener el Autorizacion en el repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def get_autorizaciones_por_empleado(db, idEmpleado, from_date, to_date):
        cursor = None

        try:
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT 
                tah.fecha_registro,
                tah.idEmpleado,
                CONCAT_WS(' ',
                    te.firstName,
                    te.secondName,
                    te.lastName,
                    te.lastName2 
                ) AS nombre_completo,
                CONCAT_WS(' - ',
                    COALESCE(tmi.entrada_area, tmi.entrada_garita),
                    COALESCE(tmi.salida_area, tmi.salida_garita)
                ) AS horario,	
                tmi.hora_simple,
                tmi.hora_doble,
                tmi.total_horas,
                tah.horas_autorizadas
            FROM turnos_autorizacion_horas tah 
            LEFT JOIN 
                turnos_marcaje_importado tmi 
                ON tah.idEmpleado = tmi.idEmpleado 
                AND tah.fecha_registro = tmi.fecha 
            LEFT JOIN 
                turnos_empleado te 
                ON tah.idEmpleado = te.idEmpleado 
            WHERE 
                tah.idEmpleado = %s
                AND tah.fecha_registro >= %s
                AND tah.fecha_registro <= %s
            """

            cursor.execute(query, (idEmpleado, from_date, to_date,))

            return cursor.fetchall()
        
        except Exception as ex:
            raise Exception(f"No se pudo obtener el registro en el repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def getAutorizacionByEmpleado(db, idEmpleado):
        cursor = None

        try:
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT *
            FROM turnos_autorizacion_horas
            WHERE idEmpleado = %s
            """

            cursor.execute(query, (idEmpleado,))
            autorizaciones = cursor.fetchall()

            return autorizaciones
        
        except Exception as ex:
            return {"error": f"No se puede encontrar por nombre en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def getAutorizaciones(db):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT * 
            FROM turnos_autorizacion_horas
            """
            cursor.execute(query)

            autorizaciones = cursor.fetchall()

            return autorizaciones
        
        except Exception as ex:
            return {"error": f"No se pueden listar los autorizaciones en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def get_autorizaciones_lista(db):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT 
                tah.idAutorizacion,
                te.idEmpleado,
                te.badgeNumber,
                CONCAT_WS(' ',
                    COALESCE(te.firstName, ''),
                    COALESCE(te.secondName, ''),
                    COALESCE(te.lastName, ''),
                    COALESCE(te.lastName2, '')
                ) AS nombre_completo,
                tah.fecha_registro,
                tah.horas_autorizadas,
                CASE 
                    WHEN tah.autorizado_horas_extra = 0 THEN 'No'
                    ELSE 'Sí'
                END AS autorizado_horas_extra,
                tah.observacion_autorizacion,
                tah.fecha_autorizacion,
                tu.nombre_usuario
            FROM 
                turnos_autorizacion_horas tah
            LEFT JOIN
                turnos_empleado te 
                ON tah.idEmpleado = te.idEmpleado 
            LEFT JOIN
                turnos_usuario tu 
                ON tah.idUsuario_autorizacion = tu.idUsuario 
            """
            cursor.execute(query)

            autorizaciones = cursor.fetchall()

            return autorizaciones
        
        except Exception as ex:
            return {"error": f"No se pueden listar los autorizaciones en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def get_detalles_autorizaciones(db, from_date, to_date, idDepartamento):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT 
                x.*,
                x.total_horas - total_digitado AS diferencia,
                x.total_horas AS total_horas_autorizables,    
                tah.horas_autorizadas,
                COALESCE(tah.autorizado_horas_extra, 0) AS autorizado_horas_extra,
                tah.observacion_autorizacion,
                tah.idUsuario_autorizacion,
                tah.fecha_autorizacion
            FROM (
                SELECT
                    tmi.idEmpleado,
                    tr.idRegistro AS idRegistro,
                    CONCAT_WS(' ',
                        te.firstName,
                        te.secondName,
                        te.lastName,
                        te.lastName2
                    ) AS nombre_completo,
                    tmi.fecha AS fecha_registro,
                    th.hora_inicio AS hora_entrada,
                    tr.hora_inicio AS hora_entrada_digitada,
                    tmi.entrada_area  AS hora_entrada_marcaje,
                    tmi.entrada_garita AS hora_entrada_garita,
                    th.hora_fin AS hora_salida,
                    tr.hora_fin AS hora_salida_digitada,
                    tmi.salida_area AS hora_salida_marcaje,
                    tmi.salida_garita  AS hora_salida_garita,
                    -- Llegó antes de la hora de entrada
                    CASE
                        WHEN COALESCE(tr.hora_inicio, tmi.entrada_area , tmi.entrada_garita ) < th.hora_inicio
                        THEN 
                            CASE
                                WHEN ROUND((TIME_TO_SEC(TIMEDIFF(th.hora_inicio, COALESCE(tr.hora_inicio, tmi.entrada_area , tmi.entrada_garita))) / 3600), 2) %% 1 > 0.5
                                THEN FLOOR(ROUND((TIME_TO_SEC(TIMEDIFF(th.hora_inicio, COALESCE(tr.hora_inicio, tmi.entrada_area , tmi.entrada_garita))) / 3600), 2)) + 0.5
                                WHEN ROUND((TIME_TO_SEC(TIMEDIFF(th.hora_inicio, COALESCE(tr.hora_inicio, tmi.entrada_area , tmi.entrada_garita))) / 3600), 2) %% 1 < 0.5
                                THEN FLOOR(ROUND((TIME_TO_SEC(TIMEDIFF(th.hora_inicio, COALESCE(tr.hora_inicio, tmi.entrada_area , tmi.entrada_garita))) / 3600), 2))
                                ELSE ROUND((TIME_TO_SEC(TIMEDIFF(th.hora_inicio, COALESCE(tr.hora_inicio, tmi.entrada_area , tmi.entrada_garita))) / 3600), 2)
                            END 
                        ELSE 0
                    END AS horas_temprano,
                    -- Salió después de la hora de salida
                    CASE
                        WHEN COALESCE(tr.hora_fin, tmi.salida_area, tmi.salida_garita) > th.hora_fin
                        THEN
                            CASE
                                WHEN ROUND((TIME_TO_SEC(TIMEDIFF(COALESCE(tr.hora_fin, tmi.salida_area, tmi.salida_garita), th.hora_fin)) / 3600), 2)  %% 1 > 0.5
                                THEN FLOOR(ROUND((TIME_TO_SEC(TIMEDIFF(COALESCE(tr.hora_fin, tmi.salida_area, tmi.salida_garita), th.hora_fin)) / 3600), 2)) + 0.5
                                WHEN ROUND((TIME_TO_SEC(TIMEDIFF(COALESCE(tr.hora_fin, tmi.salida_area, tmi.salida_garita), th.hora_fin)) / 3600), 2)  %% 1 < 0.5
                                THEN FLOOR(ROUND((TIME_TO_SEC(TIMEDIFF(COALESCE(tr.hora_fin, tmi.salida_area, tmi.salida_garita), th.hora_fin)) / 3600), 2))
                                ELSE ROUND((TIME_TO_SEC(TIMEDIFF(COALESCE(tr.hora_fin, tmi.salida_area, tmi.salida_garita), th.hora_fin)) / 3600), 2)
                            END            
                        ELSE 0
                    END AS horas_tarde,
                    COALESCE(tr.diferencia_horas, 0) AS total_digitado,
                    tmi.total_horas AS total_horas
                FROM 
                    turnos_marcaje_importado tmi 
                LEFT JOIN 	
                    turnos_registro tr 
                    ON tmi.idEmpleado = tr.idEmpleado 
                    AND tmi.fecha = tr.fecha_inicio 
                LEFT JOIN 
                    turnos_empleado te
                    ON te.idEmpleado = tmi.idEmpleado
                LEFT JOIN 
                    turnos_proceso tp
                    ON te.idProceso = tp.idProceso 
                LEFT JOIN 
                    turnos_linea tl
                    ON tp.idLinea = tl.idLinea 
                LEFT JOIN 
                    turnos_centro_de_costo tcdc
                    ON tl.idCentro  = tcdc.idCentro  
                LEFT JOIN 
                    turnos_turno tt
                    ON te.idEmpleado = tt.idEmpleado
                    AND tt.fecha_fin IS NULL
                LEFT JOIN 
                    turnos_horario th
                    ON tt.idHorario = th.idHorario        
                WHERE 
                    tmi.fecha >= %s
                    AND tmi.fecha <= %s
                    AND tcdc.idDepartamento = %s
                    and te.aplica_para_horas_extra = 1
            ) x
            LEFT JOIN turnos_autorizacion_horas tah
                ON tah.idEmpleado = x.idEmpleado
                AND tah.fecha_registro = x.fecha_registro 
            WHERE x.total_horas  > 0 
            ORDER BY x.idEmpleado 
            """
            cursor.execute(query, (from_date, to_date, idDepartamento,))

            autorizaciones = cursor.fetchall()

            return autorizaciones
        
        except Exception as ex:
            raise Exception (f"No se pueden listar los autorizaciones en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()
    

    @staticmethod
    def guardar_autorizacion(
            db, 
            idEmpleado,
            fecha_registro,
            horas_autorizadas,
            autorizado_horas_extra,
            observacion_autorizacion,
            fecha_autorizacion,
            idUsuario_autorizacion,
        ):
        cursor = None

        try:
            cursor = db.connection.cursor()
            
            query = """
                INSERT INTO turnos_autorizacion_horas (
                    idEmpleado,
                    fecha_registro,
                    horas_autorizadas,
                    autorizado_horas_extra,
                    observacion_autorizacion,
                    fecha_autorizacion,
                    idUsuario_autorizacion
                )
                VALUES (
                    %s,
                    %s,
                    %s,
                    %s,
                    %s,
                    %s,
                    %s
                )
                ON DUPLICATE KEY UPDATE
                    horas_autorizadas = VALUES(horas_autorizadas),
                    autorizado_horas_extra = VALUES(autorizado_horas_extra),
                    observacion_autorizacion = VALUES(observacion_autorizacion),
                    idUsuario_autorizacion = VALUES(idUsuario_autorizacion),
                    fecha_autorizacion = %s;
                """
            cursor.execute(query, (
                idEmpleado,
                fecha_registro,
                horas_autorizadas,
                autorizado_horas_extra,
                observacion_autorizacion,
                fecha_autorizacion,
                idUsuario_autorizacion,
                fecha_autorizacion
            ))
            
            db.connection.commit()

            newAutorizacion = {
                "idAutorizacion": cursor.lastrowid, 
                "idEmpleado": idEmpleado,
                "fecha_registro": fecha_registro,
                "horas_autorizadas": horas_autorizadas,
                "autorizado_horas_extra": autorizado_horas_extra,
                "observacion_autorizacion": observacion_autorizacion,
                "fecha_autorizacion": fecha_autorizacion,
                "idUsuario_autorizacion": idUsuario_autorizacion,
            }

            return newAutorizacion
        
        except Exception as ex:
            db.connection.rollback()
            
            raise Exception(f"No se pudo crear autorizacion en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    """ REPORTE """
    @staticmethod
    def get_detalles_autorizaciones_reporte(db, from_date, to_date, idDepartamento):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT 
                x.*,
                x.total_horas - total_digitado AS diferencia,
                x.total_horas AS total_horas_autorizables,    
                tah.horas_autorizadas,
                COALESCE(tah.autorizado_horas_extra, 0) AS autorizado_horas_extra,
                tah.observacion_autorizacion,
                tah.idUsuario_autorizacion,
                tah.fecha_autorizacion
            FROM (
                SELECT
                    tmi.idEmpleado,
                    te.badgeNumber,
                    tr.idRegistro AS idRegistro,
                    CONCAT_WS(' ',
                        te.firstName,
                        te.secondName,
                        te.lastName,
                        te.lastName2
                    ) AS nombre_completo,
                    tmi.fecha AS fecha_registro,
                    th.hora_inicio AS hora_entrada,
                    tr.hora_inicio AS hora_entrada_digitada,
                    tmi.entrada_area  AS hora_entrada_marcaje,
                    tmi.entrada_garita AS hora_entrada_garita,
                    th.hora_fin AS hora_salida,
                    tr.hora_fin AS hora_salida_digitada,
                    tmi.salida_area AS hora_salida_marcaje,
                    tmi.salida_garita  AS hora_salida_garita,
                    -- Llegó antes de la hora de entrada
                    CASE
                        WHEN COALESCE(tr.hora_inicio, tmi.entrada_area , tmi.entrada_garita ) < th.hora_inicio
                        THEN 
                            CASE
                                WHEN ROUND((TIME_TO_SEC(TIMEDIFF(th.hora_inicio, COALESCE(tr.hora_inicio, tmi.entrada_area , tmi.entrada_garita))) / 3600), 2) %% 1 > 0.5
                                THEN FLOOR(ROUND((TIME_TO_SEC(TIMEDIFF(th.hora_inicio, COALESCE(tr.hora_inicio, tmi.entrada_area , tmi.entrada_garita))) / 3600), 2)) + 0.5
                                WHEN ROUND((TIME_TO_SEC(TIMEDIFF(th.hora_inicio, COALESCE(tr.hora_inicio, tmi.entrada_area , tmi.entrada_garita))) / 3600), 2) %% 1 < 0.5
                                THEN FLOOR(ROUND((TIME_TO_SEC(TIMEDIFF(th.hora_inicio, COALESCE(tr.hora_inicio, tmi.entrada_area , tmi.entrada_garita))) / 3600), 2))
                                ELSE ROUND((TIME_TO_SEC(TIMEDIFF(th.hora_inicio, COALESCE(tr.hora_inicio, tmi.entrada_area , tmi.entrada_garita))) / 3600), 2)
                            END 
                        ELSE 0
                    END AS horas_temprano,
                    -- Salió después de la hora de salida
                    CASE
                        WHEN COALESCE(tr.hora_fin, tmi.salida_area, tmi.salida_garita) > th.hora_fin
                        THEN
                            CASE
                                WHEN ROUND((TIME_TO_SEC(TIMEDIFF(COALESCE(tr.hora_fin, tmi.salida_area, tmi.salida_garita), th.hora_fin)) / 3600), 2)  %% 1 > 0.5
                                THEN FLOOR(ROUND((TIME_TO_SEC(TIMEDIFF(COALESCE(tr.hora_fin, tmi.salida_area, tmi.salida_garita), th.hora_fin)) / 3600), 2)) + 0.5
                                WHEN ROUND((TIME_TO_SEC(TIMEDIFF(COALESCE(tr.hora_fin, tmi.salida_area, tmi.salida_garita), th.hora_fin)) / 3600), 2)  %% 1 < 0.5
                                THEN FLOOR(ROUND((TIME_TO_SEC(TIMEDIFF(COALESCE(tr.hora_fin, tmi.salida_area, tmi.salida_garita), th.hora_fin)) / 3600), 2))
                                ELSE ROUND((TIME_TO_SEC(TIMEDIFF(COALESCE(tr.hora_fin, tmi.salida_area, tmi.salida_garita), th.hora_fin)) / 3600), 2)
                            END            
                        ELSE 0
                    END AS horas_tarde,
                    COALESCE(tr.diferencia_horas, 0) AS total_digitado,
                    tmi.total_horas AS total_horas
                FROM 
                    turnos_marcaje_importado tmi 
                LEFT JOIN 	
                    turnos_registro tr 
                    ON tmi.idEmpleado = tr.idEmpleado 
                    AND tmi.fecha = tr.fecha_inicio 
                LEFT JOIN 
                    turnos_empleado te
                    ON te.idEmpleado = tmi.idEmpleado
                LEFT JOIN 
                    turnos_proceso tp
                    ON te.idProceso = tp.idProceso 
                LEFT JOIN 
                    turnos_linea tl
                    ON tp.idLinea = tl.idLinea 
                LEFT JOIN 
                    turnos_centro_de_costo tcdc
                    ON tl.idCentro  = tcdc.idCentro  
                LEFT JOIN 
                    turnos_turno tt
                    ON te.idEmpleado = tt.idEmpleado
                    AND tt.fecha_fin IS NULL
                LEFT JOIN 
                    turnos_horario th
                    ON tt.idHorario = th.idHorario        
                WHERE 
                    tmi.fecha >= %s
                    AND tmi.fecha <= %s
                    AND tcdc.idDepartamento = %s
                    and te.aplica_para_horas_extra = 1
            ) x
            LEFT JOIN turnos_autorizacion_horas tah
                ON tah.idEmpleado = x.idEmpleado
                AND tah.fecha_registro = x.fecha_registro 
            WHERE x.total_horas  > 0 
            ORDER BY x.idEmpleado 
            """
            cursor.execute(query, (from_date, to_date, idDepartamento,))

            autorizaciones = cursor.fetchall()

            return autorizaciones
        
        except Exception as ex:
            raise Exception (f"No se pueden listar los autorizaciones en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def get_detalles_pendientes_reporte(db, from_date, to_date, idDepartamento):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT 
                x.*,
                x.total_horas - x.total_digitado AS diferencia
            FROM (
                SELECT
                    te.badgeNumber,
                    tr.idRegistro,
                    te.idEmpleado,
                    CONCAT_WS(' ',
                        te.firstName,
                        te.secondName,
                        te.lastName,
                        te.lastName2
                    ) AS nombre_completo,
                    tmi.fecha as fecha_registro,
                    COALESCE(tr.diferencia_horas, 0) AS total_digitado,
                    tmi.total_horas AS total_horas
                FROM 
                    turnos_marcaje_importado tmi 
                LEFT JOIN 	
                    turnos_registro tr 
                    ON tmi.idEmpleado = tr.idEmpleado 
                    AND tmi.fecha = tr.fecha_inicio 
                LEFT JOIN 
                    turnos_empleado te
                    ON te.idEmpleado = tmi.idEmpleado
                LEFT JOIN 
                    turnos_proceso tp
                    ON te.idProceso = tp.idProceso 
                LEFT JOIN 
                    turnos_linea tl
                    ON tp.idLinea = tl.idLinea 
                LEFT JOIN 
                    turnos_centro_de_costo tcdc
                    ON tl.idCentro  = tcdc.idCentro  
                LEFT JOIN 
                    turnos_turno tt
                    ON te.idEmpleado = tt.idEmpleado
                    AND tt.fecha_fin IS NULL
                LEFT JOIN 
                    turnos_horario th
                    ON tt.idHorario = th.idHorario        
                WHERE 
                    tmi.fecha >= %s
                    AND tmi.fecha <= %s
                    AND tcdc.idDepartamento = %s
                    and te.aplica_para_horas_extra = 1
                ) x
            LEFT JOIN turnos_autorizacion_horas tah
                ON tah.idEmpleado = x.idEmpleado
                AND tah.fecha_registro = x.fecha_registro
            WHERE 
                x.total_horas > 0 
                AND COALESCE(tah.autorizado_horas_extra, 0) <> 1
                AND (x.total_horas - x.total_digitado) > 0
            ORDER BY x.idEmpleado
            """
            cursor.execute(query, (from_date, to_date, idDepartamento,))

            autorizaciones = cursor.fetchall()

            return autorizaciones
        
        except Exception as ex:
            raise Exception (f"No se pueden listar los autorizaciones en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def get_resumen_horas_autorizadas_reporte(db, from_date, to_date, idDepartamento):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT 
                tah.idEmpleado, 
                CONCAT_WS(' ',
                    te.firstName,
                    te.secondName,
                    te.lastName,
                    te.lastName2
                ) AS nombre_completo,
                SUM(tah.horas_autorizadas) AS suma_horas_autorizadas
            FROM 
                turnos_autorizacion_horas tah 
            INNER JOIN 
                turnos_empleado te
                ON te.idEmpleado = tah.idEmpleado 
            LEFT JOIN turnos_proceso tp 
                ON te.idProceso = tp.idProceso 
            LEFT JOIN turnos_linea tl
                ON tp.idLinea  = tl.idLinea 
            LEFT JOIN turnos_centro_de_costo tcdc  
                ON tl.idCentro  = tcdc.idCentro 
            LEFT JOIN turnos_departamento td 
                ON tcdc.idDepartamento  = td.idDepartamento
            WHERE 
                tah.fecha_registro >= %s
                AND tah.fecha_registro <= %s
                AND td.idDepartamento = %s
                AND te.aplica_para_horas_extra = 1
            GROUP BY 
                tah.idEmpleado 
            HAVING 
                SUM(tah.horas_autorizadas) > 0
            ORDER BY 
                tah.idEmpleado
            """
            cursor.execute(query, (from_date, to_date, idDepartamento,))

            autorizaciones = cursor.fetchall()

            return autorizaciones
        
        except Exception as ex:
            raise Exception (f"No se pueden listar las horas autorizadas por empleado en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def get_horas_autorizadas_por_empleado_linea_fecha(db, from_date, to_date, idDepartamento):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT
                tah.idEmpleado, 
                CONCAT_WS(' ',
                    te.firstName,
                    te.secondName,
                    te.lastName,
                    te.lastName2
                ) AS nombre_completo,
                tah.fecha_registro,
                tcdc.nombre_centro,
                COALESCE(tl.nombre_linea, tl_actual.nombre_linea) AS nombre_linea,
                tah.horas_autorizadas
            FROM 
                turnos_autorizacion_horas tah 
            LEFT JOIN 
                turnos_empleado te
                ON tah.idEmpleado = te.idEmpleado 
            LEFT JOIN 
                turnos_proceso tp
                ON tp.idProceso = te.idProceso
            LEFT JOIN 
                turnos_linea tl_actual
                ON tl_actual.idLinea = tp.idLinea
            LEFT JOIN 
                turnos_registro tr
                ON tah.fecha_registro = tr.fecha_inicio 
                and tah.idEmpleado = tr.idEmpleado 
            INNER JOIN 
                turnos_centro_de_costo tcdc 
                ON tcdc.idCentro  = COALESCE(tr.idCentro, tl_actual.idCentro)
            LEFT JOIN 
                turnos_linea tl
                ON tl.idLinea = tr.idLinea
            WHERE 
                tah.fecha_registro >= %s
                AND tah.fecha_registro <= %s
                AND tcdc.idDepartamento = %s
            ORDER BY 
                tah.idEmpleado
            """
            cursor.execute(query, (from_date, to_date, idDepartamento,))

            autorizaciones = cursor.fetchall()

            return autorizaciones
        
        except Exception as ex:
            raise Exception (f"No se pueden listar las horas autorizadas por empleado en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def get_horas_autorizadas_por_empleado_linea(db, from_date, to_date, idDepartamento):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT 
                tah.idEmpleado, 
                CONCAT_WS(' ',
                    te.firstName,
                    te.secondName,
                    te.lastName,
                    te.lastName2
                ) AS nombre_completo,
                tcdc.nombre_centro,
                COALESCE(tl.nombre_linea, tl_actual.nombre_linea) AS nombre_linea,
                SUM(tah.horas_autorizadas) AS horas_autorizadas_linea
            FROM 
                turnos_autorizacion_horas tah 
            INNER JOIN 
                turnos_empleado te
                ON te.idEmpleado = tah.idEmpleado 
            LEFT JOIN 
                turnos_proceso tp
                ON tp.idProceso = te.idProceso
            LEFT JOIN 
                turnos_linea tl_actual
                ON tl_actual.idLinea = tp.idLinea
            LEFT JOIN 
                turnos_registro tr
                ON tah.fecha_registro = tr.fecha_inicio 
                and tah.idEmpleado = tr.idEmpleado 
            INNER JOIN 
                turnos_centro_de_costo tcdc 
                ON tcdc.idCentro  = COALESCE(tr.idCentro, tl_actual.idCentro)
            LEFT JOIN 
                turnos_linea tl
                ON tl.idLinea = tr.idLinea 
            WHERE 
                tah.fecha_registro >= %s
                AND tah.fecha_registro <= %s
                AND tcdc.idDepartamento = %s
            GROUP BY 
                tah.idEmpleado, 
                tcdc.idCentro,
                tcdc.nombre_centro, 
                COALESCE(tl.idLinea, tl_actual.idLinea),
                COALESCE(tl.nombre_linea, tl_actual.nombre_linea)
            ORDER BY 
                tah.idEmpleado;
            """
            cursor.execute(query, (from_date, to_date, idDepartamento,))

            autorizaciones = cursor.fetchall()

            return autorizaciones
        
        except Exception as ex:
            raise Exception (f"No se pueden listar las horas autorizadas por empleado en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()
    
    # Primera parte del reporte resumen_horas_autorizadas_lineas_general.xlsm 
    @staticmethod
    def get_resumen_horas_autorizadas_centros_de_costo(db, from_date, to_date, idDepartamento):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT
                c.nombre_centro,
                COALESCE(cc.horas_autorizadas, 0) AS horas_centro_costo,
                COALESCE(li.horas_autorizadas, 0) AS horas_linea,
                COALESCE(cc.horas_autorizadas, 0) - COALESCE(li.horas_autorizadas, 0) AS diferencia
            FROM 
                turnos_centro_de_costo c
                LEFT JOIN
                    turnos_linea tl 
                    ON c.idCentro = tl.idCentro 
                INNER JOIN 
                (	
                    SELECT
                        tcdc.idCentro,
                        tcdc.nombre_centro,
                        SUM(tah.horas_autorizadas) AS horas_autorizadas
                    FROM 
                        turnos_autorizacion_horas tah
                    LEFT JOIN turnos_registro tr
                        ON tr.idEmpleado = tah.idEmpleado
                        AND tr.fecha_inicio = tah.fecha_registro
                    LEFT JOIN 
                        turnos_empleado te
                        ON te.idEmpleado = tah.idEmpleado
                    LEFT JOIN 
                        turnos_proceso tp
                        ON tp.idProceso = te.idProceso
                    LEFT JOIN 
                        turnos_linea tl_actual
                        ON tl_actual.idLinea = tp.idLinea
                    RIGHT JOIN turnos_centro_de_costo tcdc
                        ON tcdc.idCentro = COALESCE(tr.idCentro, tl_actual.idCentro)
                    LEFT JOIN
                        turnos_linea tl 
                        ON tcdc.idCentro = tl.idCentro
                    WHERE
                        tah.fecha_registro >= %s
                        AND tah.fecha_registro <= %s
                        AND tcdc.idDepartamento  = %s
                    GROUP BY
                        tcdc.idCentro,
                        tcdc.nombre_centro
                    ORDER BY 
                        tcdc.nombre_centro
                ) cc
                ON cc.idCentro = c.idCentro
                LEFT JOIN 
                (
                    SELECT
                        COALESCE(
                            tl.idLinea,
                            tl_actual.idLinea
                        ) AS idLinea,
                        COALESCE(
                            tl.nombre_linea,
                            tl_actual.nombre_linea
                        ) AS nombre_linea,
                        SUM(tah.horas_autorizadas) AS horas_autorizadas
                    FROM turnos_autorizacion_horas tah
                    LEFT JOIN 
                        turnos_empleado te
                        ON te.idEmpleado = tah.idEmpleado
                    LEFT JOIN 
                        turnos_proceso tp
                        ON tp.idProceso = te.idProceso
                    LEFT JOIN 
                        turnos_linea tl_actual
                        ON tl_actual.idLinea = tp.idLinea
                    LEFT JOIN turnos_registro tr
                        ON tr.idEmpleado = tah.idEmpleado
                        AND tr.fecha_inicio = tah.fecha_registro
                    LEFT JOIN turnos_centro_de_costo tcdc
                        ON tcdc.idCentro = COALESCE(tr.idCentro, tl_actual.idCentro)
                    LEFT JOIN
                        turnos_linea tl 
                        ON tl.idLinea = COALESCE(tr.idLinea, tl_actual.idLinea)
                    WHERE
                        tah.fecha_registro >= %s
                        AND tah.fecha_registro <= %s
                        AND tcdc.idDepartamento  = %s
                    GROUP BY
                        COALESCE(
                            tl.idLinea,
                            tl_actual.idLinea
                        ),
                        COALESCE(
                            tl.nombre_linea,
                            tl_actual.nombre_linea
                        )
                    ORDER BY 
                        nombre_linea
                ) li
                ON li.idLinea = tl.idLinea
            ORDER BY 
                c.nombre_centro;
            """
            cursor.execute(query, (from_date, to_date, idDepartamento, from_date, to_date, idDepartamento,))

            autorizaciones = cursor.fetchall()

            return autorizaciones
        
        except Exception as ex:
            raise Exception (f"No se pueden listar las horas autorizadas por centro de costo y línea en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()
    
    # Segunda parte parte del reporte resumen_horas_autorizadas_lineas_general.xlsm 
    @staticmethod
    def get_resumen_horas_autorizadas_centros_asignados(db, from_date, to_date, idDepartamento):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT
                tcdc.nombre_centro,
                COALESCE(
                    tl.nombre_linea,
                    tl_actual.nombre_linea
                ) AS nombre_linea,
                SUM(tah.horas_autorizadas) as horas_autorizadas_linea
            FROM 
                turnos_autorizacion_horas tah 
            LEFT JOIN 	
                turnos_registro tr
                ON tah.idEmpleado  = tr.idEmpleado  
                AND tah.fecha_registro = tr.fecha_inicio 
            LEFT JOIN 
                turnos_linea tl 
                ON tl.idLinea = tr.idLinea 
            LEFT JOIN 
                turnos_empleado te
                ON tah.idEmpleado = te.idEmpleado
            LEFT JOIN 
                turnos_proceso tp
                ON tp.idProceso = te.idProceso
            LEFT JOIN 
                turnos_linea tl_actual
                ON tl_actual.idLinea = tp.idLinea
            LEFT JOIN turnos_centro_de_costo tcdc
                ON tcdc.idCentro = COALESCE(tr.idCentro, tl_actual.idCentro)
            WHERE
                tah.fecha_registro >= %s
                AND tah.fecha_registro <= %s
                AND tcdc.idDepartamento = %s
            GROUP BY 
                tcdc.idCentro,
                tcdc.nombre_centro, 
                COALESCE(
                    tl.idLinea,
                    tl_actual.idLinea
                ),
                COALESCE(
                    tl.nombre_linea,
                    tl_actual.nombre_linea
                ) 
            ORDER BY 
                tcdc.nombre_centro
            """
            cursor.execute(query, (from_date, to_date, idDepartamento,))

            autorizaciones = cursor.fetchall()

            return autorizaciones
        
        except Exception as ex:
            raise Exception (f"No se pueden listar las horas autorizadas por get_resumen_horas_autorizadas_centros_asignados: {str(ex)}")

        finally:
            if cursor:
                cursor.close()
    
    # Tercera parte parte del reporte resumen_horas_autorizadas_lineas_general.xlsm 
    @staticmethod
    def get_resumen_horas_autorizadas_lineas_asignados(db, from_date, to_date, idDepartamento):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT
                COALESCE(
                    tl.nombre_linea,
                    tl_actual.nombre_linea
                ) AS nombre_linea,
                tcdc.nombre_centro,
                SUM(tah.horas_autorizadas) AS horas_autorizadas_centro
            FROM 
                turnos_autorizacion_horas tah
            LEFT JOIN 
                turnos_registro tr 
                ON tah.idEmpleado = tr.idEmpleado 
                AND tah.fecha_registro = tr.fecha_inicio
            LEFT JOIN 
                turnos_empleado te
                ON tah.idEmpleado = te.idEmpleado
            LEFT JOIN 
                turnos_proceso tp
                ON tp.idProceso = te.idProceso
            LEFT JOIN 
                turnos_linea tl_actual
                ON tl_actual.idLinea = tp.idLinea
            LEFT JOIN turnos_centro_de_costo tcdc
                ON tcdc.idCentro = COALESCE(tr.idCentro, tl_actual.idCentro)
            LEFT JOIN turnos_linea tl
                ON tl.idLinea = tr.idLinea
            WHERE
                tah.fecha_registro >= %s
                AND tah.fecha_registro <= %s
                AND tcdc.idDepartamento = %s
            GROUP BY
                COALESCE(
                    tl.idLinea,
                    tl_actual.idLinea
                ),
                COALESCE(
                    tl.nombre_linea,
                    tl_actual.nombre_linea
                ),
                tcdc.idCentro,
                tcdc.nombre_centro
            ORDER BY
                nombre_linea;
            """
            cursor.execute(query, (from_date, to_date, idDepartamento,))

            autorizaciones = cursor.fetchall()

            return autorizaciones
        
        except Exception as ex:
            raise Exception (f"No se pueden listar las horas autorizadas por línea en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()
    
    # Cuarta parte parte del reporte resumen_horas_autorizadas_lineas_general.xlsm 
    @staticmethod
    def get_resumen_horas_autorizadas_lineas(db, from_date, to_date, idDepartamento):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT
                COALESCE(
                    tl.nombre_linea,
                    tl_actual.nombre_linea
                ) AS nombre_linea,
                SUM(tah.horas_autorizadas) AS horas_autorizadas
            FROM turnos_autorizacion_horas tah
            LEFT JOIN 
                turnos_registro tr 
                ON tah.idEmpleado = tr.idEmpleado
                AND tah.fecha_registro = tr.fecha_inicio 
            LEFT JOIN 
                turnos_empleado te
                ON te.idEmpleado = tah.idEmpleado
            LEFT JOIN 
                turnos_proceso tp
                ON tp.idProceso = te.idProceso
            LEFT JOIN 
                turnos_linea tl_actual
                ON tl_actual.idLinea = tp.idLinea
            INNER JOIN turnos_centro_de_costo tcdc
                ON tcdc.idCentro = COALESCE(tr.idCentro, tl_actual.idCentro)
            LEFT JOIN turnos_linea tl
                ON tl.idLinea = tr.idLinea
            WHERE
                tah.fecha_registro >= %s
                AND tah.fecha_registro <= %s
                AND tcdc.idDepartamento = %s
            GROUP BY
                COALESCE(
                    tl.idLinea,
                    tl_actual.idLinea
                ),
                COALESCE(
                    tl.nombre_linea,
                    tl_actual.nombre_linea
                )
            ORDER BY
                nombre_linea;
            """
            cursor.execute(query, (from_date, to_date, idDepartamento,))

            autorizaciones = cursor.fetchall()

            return autorizaciones
        
        except Exception as ex:
            raise Exception (f"No se pueden listar las horas autorizadas por centro de costo en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def create_autorizacion(
        db, 
        idEmpleado, 
        fecha_registro, 
        horas_autorizadas, 
        autorizado_horas_extra, 
        observacion_autorizacion, 
        fecha_autorizacion, 
        idUsuario_autorizacion
        ):
            cursor = None

            try:
                data = AutorizacionRepository.get_autorizaciones_lista(db)
                                
                exists = any(
                    int(idEmpleado) == int(row["idEmpleado"]) 
                    and fecha_registro == row["fecha_registro"]
                    for row in data
                )
    
                if exists:
                    return {
                        "error": f"Ya existe una autorización para el empleado {idEmpleado} en dicha fecha {fecha_registro}"
                    }

                cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

                query = """
                    INSERT INTO turnos_autorizacion_horas (
                        idEmpleado, 
                        fecha_registro, 
                        horas_autorizadas, 
                        autorizado_horas_extra, 
                        observacion_autorizacion, 
                        fecha_autorizacion, 
                        idUsuario_autorizacion
                    ) 
                    VALUES (
                        %s,
                        %s,
                        %s,
                        %s,
                        %s,
                        %s,
                        %s
                    );
                """

                cursor.execute(query, (idEmpleado, fecha_registro, horas_autorizadas, autorizado_horas_extra, observacion_autorizacion, fecha_autorizacion, idUsuario_autorizacion,))

                db.connection.commit()
                
                return {
                    "idEmpleado": idEmpleado, 
                    "fecha_registro": fecha_registro, 
                    "horas_autorizadas": horas_autorizadas, 
                    "autorizado_horas_extra": autorizado_horas_extra, 
                    "observacion_autorizacion": observacion_autorizacion, 
                    "fecha_autorizacion": fecha_autorizacion, 
                    "idUsuario_autorizacion": idUsuario_autorizacion
                }

            except Exception as ex:
                raise Exception (f"No se pudo insertar en turnos_autorizacion_horas en repositorio: {str(ex)}")

            finally:
                if cursor:
                    cursor.close()

    @staticmethod
    def update_autorizacion(
        db,
        idAutorizacion,
        idEmpleado,
        fecha_registro,
        horas_autorizadas,
        autorizado_horas_extra,
        observacion_autorizacion,
        fecha_autorizacion,
        idUsuario_autorizacion
        ):
            cursor = None

            try:
                data = AutorizacionRepository.get_autorizaciones_lista(db)
                
                exists = any(
                    int(idEmpleado) == int(row["idEmpleado"]) 
                    and fecha_registro == row["fecha_registro"]
                    and int(row["idAutorizacion"]) != int(idAutorizacion)
                    for row in data
                )
    
                if exists:
                    return {
                        "error": f"Ya existe una autorización para el empleado {idEmpleado} en dicha fecha {fecha_registro}"
                    }
    
                cursor = db.connection.cursor()
                
                query = """
                    UPDATE turnos_autorizacion_horas SET 
                        idEmpleado = %s,
                        fecha_registro = %s,
                        horas_autorizadas = %s,
                        autorizado_horas_extra = %s,
                        observacion_autorizacion = %s,
                        fecha_autorizacion = %s,
                        idUsuario_autorizacion = %s
                    WHERE 
                        idAutorizacion = %s
                    """
                
                cursor.execute(query, (
                    idEmpleado, 
                    fecha_registro, 
                    horas_autorizadas, 
                    autorizado_horas_extra, 
                    observacion_autorizacion, 
                    fecha_autorizacion, 
                    idUsuario_autorizacion,
                    idAutorizacion,
                ))
                
                db.connection.commit()
    
                editedAutorizacion = {
                    "idAutorizacion": idAutorizacion,
                    "idEmpleado": idEmpleado,
                    "fecha_registro": fecha_registro,
                    "horas_autorizadas": horas_autorizadas,
                    "autorizado_horas_extra": autorizado_horas_extra,
                    "observacion_autorizacion": observacion_autorizacion,
                    "fecha_autorizacion": fecha_autorizacion,
                    "idUsuario_autorizacion": idUsuario_autorizacion
                }
    
                return {"mensaje": f"Autorizacion actualizada correctamente. {editedAutorizacion}"}

            except Exception as ex:
                db.connection.rollback()
                raise Exception (f"No se pudo actualizar en turnos_autorizacion_horas en repositorio: {str(ex)}")

            finally:
                if cursor:
                    cursor.close()

    @staticmethod
    def delete_autorizacion(db, idAutorizacion):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            DELETE FROM turnos_autorizacion_horas
            WHERE idAutorizacion = %s
            """

            cursor.execute(query, (idAutorizacion,))
            db.connection.commit()
            
            return {"mensaje": "Autorizacion eliminada."}
        
        except Exception as ex:
            db.connection.rollback()
            return {"error": f"No se pudo eliminar autorización en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def exist_autorizacion(db, idEmpleado, fecha_registro):
        cursor = None

        try:
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT
                *,
                1 AS "existe"
            FROM turnos_autorizacion_horas
            WHERE
                idEmpleado = %s
                AND fecha_registro = %s
            """

            cursor.execute(query, (idEmpleado, fecha_registro,))

            return cursor.fetchone()

        except Exception as ex:
            raise Exception(f"No se pudo obtener datos en repositorio: {str(ex)}")
