import MySQLdb

from app.extensions.slugify import Slugify


class DepartamentoRepository:
    @staticmethod
    def getDepartamentoById(db, id):
        cursor = None

        try:
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT *
            FROM turnos_departamento
            WHERE idDepartamento = %s
            """

            cursor.execute(query, (id,))
            departamento = cursor.fetchone()

            return departamento
        
        except Exception as ex:
            raise Exception(f"No se pudo obtener el departamento en el repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def getDepartamentoByName(db, nombre_departamento):
        cursor = None

        try:
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT *
            FROM turnos_departamento
            WHERE nombre_departamento = %s
            """

            cursor.execute(query, (nombre_departamento,))
            departamento = cursor.fetchone()

            return departamento
        
        except Exception as ex:
            return {"error": f"No se pudo obtener el departamento en el repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def getDepartamentos(db):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT * 
            FROM turnos_departamento
            ORDER BY nombre_departamento
            """
            cursor.execute(query)

            departamentos = cursor.fetchall()

            return departamentos
        
        except Exception as ex:
             raise Exception(f"No se pudo obtener el departamento en el repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def get_departamentos_por_usuario(db, idUsuario):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT
                td.idDepartamento,
                td.nombre_departamento,
                CASE
                    WHEN tud.idUsuario IS NOT NULL THEN 1
                    ELSE 0
                END AS asignado
            FROM turnos_departamento td 
            LEFT JOIN turnos_usuario_departamento tud
                ON td.idDepartamento  = tud.idDepartamento 
                AND tud.idUsuario = %s
            WHERE td.aplica_horas_extra = 1
            ORDER BY td.nombre_departamento;
            """
            cursor.execute(query, (idUsuario,))

            return cursor.fetchall()
        
        except Exception as ex:
            raise Exception(f"No se pudo obtener el departamento en el repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def getDepartamentos_ASC(db):
        cursor = None
        
        try: 
            cursor = db.connection.cursor()

            query = """
            SELECT * 
            FROM turnos_departamento
            ORDER BY nombre_departamento 
            """
            cursor.execute(query)

            departamentos = cursor.fetchall()

            return departamentos
        
        except Exception as ex:
            return {"error": f"No se pudo obtener el departamento en el repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def getDepartamentos_aplica_horas_extra(db):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT * 
            FROM turnos_departamento
            WHERE aplica_horas_extra = 1
            ORDER BY nombre_departamento
            """
            cursor.execute(query)

            departamentos = cursor.fetchall()

            return departamentos
        
        except Exception as ex:
            return {"error": f"No se pudo obtener departamentos en el repositorio: {str(ex)}"}
        
        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def createDepartamento(db, nombre_departamento, aplica_horas_extra, dept_color):
        cursor = None

        try:
            data = DepartamentoRepository.getDepartamentoByName(db, nombre_departamento)
            name_DB = ""
            if data:
                name_DB = Slugify.slugify(data["nombre_departamento"]) 

            name_slugified = Slugify.slugify(nombre_departamento) 
            
            if(name_DB == name_slugified):
                return {"error": "Departamento ya existe."}

            cursor = db.connection.cursor()
            
            query = """
                INSERT INTO turnos_departamento(nombre_departamento, aplica_horas_extra, dept_color)
                VALUES (%s, %s, %s)
                """
            
            cursor.execute(query, (nombre_departamento, aplica_horas_extra, dept_color,))
            
            db.connection.commit()

            newDepartamento = {
                "idDepartamento": cursor.lastrowid,
                "nombre_departamento": nombre_departamento,
                "aplica_horas_extra": aplica_horas_extra,
                "dept_color": dept_color,
            }

            return {"mensaje": f"Departamento creado correctamente. ID: {newDepartamento['idDepartamento']}, Nombre: {newDepartamento['nombre_departamento']}, Aplica para horas extra: {newDepartamento['aplica_horas_extra']}"}

        
        except Exception as ex:
            db.connection.rollback()
            raise Exception(f"No se pudo crear el departamento en el repositorio: {str(ex)}")
        
        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def updateDepartamento(db, idDepartamento, nombre_departamento, aplica_horas_extra, dept_color):
        cursor = None

        try: 
            data = DepartamentoRepository.getDepartamentoByName(db, nombre_departamento)
            name_DB = ""
            idDepartamento_DB = 0
            if data:
                idDepartamento_DB = int(data["idDepartamento"])
                name_DB = Slugify.slugify(data["nombre_departamento"]) 

            name_slugified = Slugify.slugify(nombre_departamento) 

            if int(idDepartamento) != idDepartamento_DB and name_slugified == name_DB:
                return {"error": f"ID del departamento ya existe. {nombre_departamento}"}

            cursor = db.connection.cursor()
            
            query = """
                UPDATE turnos_departamento SET nombre_departamento = %s, aplica_horas_extra = %s, dept_color = %s
                WHERE idDepartamento = %s
                """
            
            cursor.execute(query, (nombre_departamento, aplica_horas_extra, dept_color, idDepartamento,))
            
            db.connection.commit()

            editedDepartamento = {
                "idDepartamento": idDepartamento,
                "nombre_departamento": nombre_departamento,
                "aplica_horas_extra": aplica_horas_extra,
                "dept_color": dept_color,
            }

            return {"mensaje": f"Departamento modificado correctamente. ID: {editedDepartamento['idDepartamento']}, Nombre: {editedDepartamento['nombre_departamento']}, Aplica para horas extra: {editedDepartamento['aplica_horas_extra']}"}

        
        except Exception as ex:
            db.connection.rollback()
            return {"error": f"No se pudo modificar el departamento en el repositorio: {str(ex)}"}
        
        finally:
            if cursor:
                cursor.close()
        
    @staticmethod
    def deleteDepartamento(db, idDepartamento):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            DELETE FROM turnos_departamento
            WHERE idDepartamento = %s
            """

            cursor.execute(query, (idDepartamento,))
            db.connection.commit()
            
            return {"mensaje": "Departamento eliminado"}
        
        except Exception as ex:
            db.connection.rollback()
            return {"error": f"No se pudo eliminar el departamento en el repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()