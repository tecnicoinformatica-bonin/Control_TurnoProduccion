import MySQLdb

class EmpleadoRepository:
    @staticmethod
    def getEmpleadoById(db, id):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT *
            FROM turnos_empleado
            WHERE idEmpleado = %s
            """

            cursor.execute(query, (id,))
            empleado = cursor.fetchone()

            return empleado
        
        except Exception as ex:
            raise Exception (f"No se pudo obtener empleado por ID en el repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    def getEmpleadoByBadgeNumber(db, badgeNumber):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT *
            FROM turnos_empleado
            WHERE badgeNumber = %s
            """

            cursor.execute(query, (badgeNumber,))
            empleado = cursor.fetchone()

            return empleado
        
        except Exception as ex:
            raise Exception (f"No se pudo obtener empleado por badge en el repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def getEmpleados(db):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT * 
            FROM turnos_empleado
            """
            cursor.execute(query)

            empleados = cursor.fetchall()

            return empleados
        
        except Exception as ex:
            raise Exception ("No se pudo obtener empleados en el repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def get_empleados_lista(db):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT 
                te.idEmpleado,
                te.badgeNumber,
                CONCAT_WS(' ',
                    te.firstName,
                    te.secondName,
                    te.lastName,
                    te.lastName2
                ) AS nombre_completo,
                te.position,
                td.nombre_departamento AS departamento,
                tcdc.nombre_centro AS centro,
                tl.nombre_linea AS linea,
                tp.nombre_proceso,
                CASE
                    WHEN te.activo = 1
                    THEN 'Sí'
                    ELSE 'No'
                END AS activo,
                CONCAT_WS('',
                    th.hora_inicio,
                    ' - ',
                    th.hora_fin 
                ) AS horario
            FROM turnos_empleado te
            LEFT JOIN
                turnos_proceso tp
                ON te.idProceso  = tp.idProceso
            LEFT JOIN
                turnos_linea tl 
                ON tp.idLinea = tl.idLinea
            LEFT JOIN 
                turnos_centro_de_costo tcdc
                ON tl.idCentro = tcdc.idCentro
            LEFT JOIN 
                turnos_departamento td
                ON tcdc.idDepartamento = td.idDepartamento
            LEFT JOIN
                turnos_turno tt
                ON te.idEmpleado  = tt.idEmpleado 
            INNER join
                turnos_horario th 
                ON tt.idHorario = th.idHorario  
            """
            cursor.execute(query)

            return cursor.fetchall()
        
        except Exception as ex:
            raise Exception (f"No se pudo obtener empleados en el repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def get_empleados_id_nombre(db, ids_Department):
        cursor = None
        
        try: 
            if not ids_Department:
                return []
            
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            placeholders = ", ".join(["%s"] * len(ids_Department))

            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = f"""
            SELECT 
                te.idEmpleado,
                CONCAT_WS(' ',
                    te.firstName,
                    te.secondName,
                    te.lastName,
                    te.lastName2
                ) AS nombre_completo 
            FROM turnos_empleado te
            LEFT JOIN
                turnos_proceso tp
                ON te.idProceso = tp.idProceso
            LEFT JOIN
                turnos_linea tl
                ON tp.idLinea = tl.idLinea
            LEFT JOIN
                turnos_centro_de_costo tcdc
                ON tl.idCentro = tcdc.idCentro
            WHERE 
                te.activo = 1
                AND tcdc.idDepartamento in ({placeholders})
            ORDER BY te.firstName
            """
            cursor.execute(query, ids_Department)

            return cursor.fetchall()
        
        except Exception as ex:
            raise Exception (f"No se pudo obtener empleados en el repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def get_full_name_empleados(db):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = f"""
            SELECT CONCAT_WS(' ',
                firstName,
                secondName,
                lastName,
                lastName2
            ) AS nombre_completo
            FROM turnos_empleado;
            """
            cursor.execute(query)

            empleados = cursor.fetchall()

            return empleados
        
        except Exception as ex:
            raise Exception (f"No se pudo obtener nombres completos de empleados en el repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def getActiveEmpleadosByDepartment(db, idDepartamento):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT 
                te.idEmpleado,
                te.badgeNumber,
                te.firstName,
                te.secondName,
                te.lastName,
                te.lastName2,
                te.position,
                td.idDepartment,
                te.activo,
                tcdc.idCentro,
                tl.idLinea,
                te.idProceso,
                th.hora_inicio,
                th.hora_fin
            FROM turnos_empleado te
            LEFT JOIN 
                turnos_turno tt 
                ON te.idEmpleado = tt.idEmpleado
            LEFT JOIN
                turnos_horario th
                ON tt.idHorario = th.idHorario
            LEFT JOIN
                turnos_proceso tp
                ON te.idProceso  = tp.idProceso
            LEFT JOIN
                turnos_linea tl 
                ON tp.idLinea = tl.idLinea
            LEFT JOIN 
                turnos_centro_de_costo tcdc
                ON tl.idCentro = tcdc.idCentro
            LEFT JOIN 
                turnos_departamento td
                ON tcdc.idDepartamento = td.idDepartamento
            WHERE 
                te.activo = 1 
                AND td.idDepartamento = %s
            """
            cursor.execute(query, (idDepartamento,))

            empleados = cursor.fetchall()

            return empleados
        
        except Exception as ex:
            raise Exception (f"No se pudo obtener empleados activos en el repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def get_filter_empleados_by_department(db, idDepartamento):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT 
                e.idEmpleado, 
                e.badgeNumber,
                CONCAT_WS(' ',
                    e.firstName, 
                    e.secondName, 
                    e.lastName, 
                    e.lastName2	
                ) AS nombre_completo
            FROM turnos_empleado e 
            WHERE e.activo = 1 AND e.idDepartamento = %s
            ORDER BY e.firstName
            """
            cursor.execute(query, (idDepartamento,))

            empleados = cursor.fetchall()

            return empleados
        
        except Exception as ex:
            raise Exception (f"No se pudo obtener empleados activos en el repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def createEmpleado(db, idEmpleado, badgeNumber, firstName, secondName, lastName, lastName2, position, idDepartamento, activo, idCentro, idLinea, idProceso, idHorario):
        cursor = None

        try: 
            if(EmpleadoRepository.getEmpleadoById(db, idEmpleado)):
                return {"error": "ID del empleado ya existe."}
            
            if(EmpleadoRepository.getEmpleadoByBadgeNumber(db, badgeNumber)):
                return {"error": "Badge del empleado ya existe."}

            cursor = db.connection.cursor()
            
            query = """
                INSERT INTO turnos_empleado(idEmpleado, badgeNumber, firstName, secondName, lastName, lastName2, position, idDepartamento, activo, idCentro, idLinea, idProceso, idHorario)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """
            cursor.execute(query, (idEmpleado, badgeNumber, firstName, secondName, lastName, lastName2, position, idDepartamento, activo, idCentro, idLinea, idProceso, idHorario))
            
            db.connection.commit()

            newEmpleado = {
                "idEmpleado": idEmpleado, 
                "badgeNumber": badgeNumber, 
                "firstName": firstName, 
                "secondName": secondName, 
                "lastName": lastName, 
                "lastName2": lastName2,
                "position": position, 
                "idDepartamento": idDepartamento,
                "activo": activo,   
                "idCentro": idCentro,
                "idLinea": idLinea,
                "idProceso": idProceso,
                "idHorario": idHorario,
            }

            return {"mensaje": f"Empleado creado correctamente.",
                    "Empleado": newEmpleado
            }

        
        except Exception as ex:
            db.connection.rollback()
            
            raise Exception (f"No se pudo crear empleado en el repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def updateEmpleado(db, idEmpleado, badgeNumber, firstName, secondName, lastName, lastName2, position, idDepartamento, activo, idCentro, oldIdEmpleado, idLinea, idProceso, idHorario, oldBadgeNumber):
        cursor = None

        try: 
            existingId = EmpleadoRepository.getEmpleadoById(db, idEmpleado)
            existingBadgeNumber = EmpleadoRepository.getEmpleadoByBadgeNumber(db, badgeNumber)

            if existingId and int(existingId[0]) != int(oldIdEmpleado):
                return {"error": f"ID del empleado ya existe. {existingId[0]}"}
            
            if existingBadgeNumber and int(existingBadgeNumber[1]) != int(oldBadgeNumber):
                return {"error": f"Badge del empleado ya existe. {existingBadgeNumber[0]}"}

            cursor = db.connection.cursor()
            
            query = """
                UPDATE turnos_empleado SET idEmpleado = %s, badgeNumber = %s, firstName = %s, secondName = %s, lastName = %s, lastName2 = %s, position = %s, idDepartamento = %s, activo = %s, idCentro = %s, idLinea = %s, idProceso = %s, idHorario = %s
                WHERE idEmpleado = %s
                """
            
            cursor.execute(query, (idEmpleado, badgeNumber, firstName, secondName, lastName, lastName2, position, idDepartamento, activo, idCentro, idLinea, idProceso, idHorario, oldIdEmpleado))
            
            db.connection.commit()

            editedEmpleado = {
                "idEmpleado": idEmpleado, 
                "badgeNumber": badgeNumber, 
                "firstName": firstName, 
                "secondName": secondName, 
                "lastName": lastName, 
                "lastName2": lastName2,
                "position": position, 
                "idDepartamento": idDepartamento,
                "activo": activo,
                "idCentro": idCentro,
                "idHorario": idHorario,
            }

            return {
                "mensaje": f"Empleado modificado correctamente.",
                "Empleado": editedEmpleado
            }
        
        except Exception as ex:
            db.connection.rollback()
            
            raise Exception (f"No se pudo modificar empleado en el repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()
        
    @staticmethod
    def deleteEmpleado(db, idEmpleado):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            DELETE FROM turnos_empleado
            WHERE idEmpleado = %s
            """

            cursor.execute(query, (idEmpleado,))
            db.connection.commit()
            
            return {"mensaje": "Empleado eliminado"}
        
        except Exception as ex:
            db.connection.rollback()
            raise Exception (f"error {str(ex)}")

        finally:
            if cursor:
                cursor.close()