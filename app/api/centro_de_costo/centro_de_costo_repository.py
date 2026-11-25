import MySQLdb

from app.extensions.slugify import Slugify

class Centro_de_costoRepository:
    @staticmethod
    def getCentro_de_costoById(db, id):
        cursor = None

        try:
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT *
            FROM turnos_centro_de_costo
            WHERE idCentro = %s
            """

            cursor.execute(query, (id,))
            centro_de_costo = cursor.fetchone()

            return centro_de_costo
        
        except Exception as ex:
            return {"error": f"No se pudo obtener centro de costo por ID en repositorio {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
   
    @staticmethod
    def get_centro_de_costo_by_name_and_department(db, nombre_centro, idDepartamento):
        cursor = None

        try:
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT
                tcdc.idCentro,
                tcdc.nombre_centro,
                tcdc.idDepartamento
            FROM 
                turnos_centro_de_costo tcdc
            WHERE 
                nombre_centro = %s
                AND idDepartamento = %s
            """

            cursor.execute(query, (nombre_centro, idDepartamento,))
            centro_de_costo = cursor.fetchone()

            return centro_de_costo
        
        except Exception as ex:
            return {"error": f"No se pudo obtener centro de costo por ID en repositorio {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def getCentros_de_costoByDepartment(db, idDepartamento):
        cursor = None

        try:
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT *
            FROM turnos_centro_de_costo
            WHERE idDepartamento = %s
            """

            cursor.execute(query, (idDepartamento,))
            centro_de_costo = cursor.fetchall()

            return centro_de_costo
        
        except Exception as ex:
            return {"error": f"No se pudo obtener centro de costo por ID en repositorio {str(ex)}"}

        finally:
            if cursor:
                cursor.close()

    def getCentro_de_costoByName(db, nombre_centro):
        cursor = None

        try:
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT *
            FROM turnos_centro_de_costo
            WHERE nombre_centro = %s
            """

            cursor.execute(query, (nombre_centro,))
            centros_de_costo = cursor.fetchone()

            return centros_de_costo
        
        except Exception as ex:
            return {"error": f"No se puede encontrar por nombre en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def getCentros_de_costo(db):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT * 
            FROM turnos_centro_de_costo
            """
            cursor.execute(query)

            return cursor.fetchall()
        
        except Exception as ex:
            raise Exception(f"No se pudo encontrar centros de costo en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()
    
    @staticmethod
    def get_centros_de_costo_detalle(db):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT
                tcdc.idCentro,
                tcdc.nombre_centro,
                td.nombre_departamento
            FROM 	
                turnos_centro_de_costo tcdc 
            LEFT JOIN 	
                turnos_departamento td 
                ON tcdc.idDepartamento = td.idDepartamento 
            """
            cursor.execute(query)

            return cursor.fetchall()
        
        except Exception as ex:
            raise Exception(f"No se pudo encontrar centros de costo en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def createCentro_de_costo(db, nombre_centro, idDepartamento):
        cursor = None

        try:
            data = Centro_de_costoRepository.getCentros_de_costo(db)
            slugNameCentro_de_costo = Slugify.slugify(nombre_centro)
            idDepartamento = int(idDepartamento)

            """  Row[2] is the idDepartamento an row[1] es el nombre_centro """
            exists = any(
                int(row["idDepartamento"]) == idDepartamento and Slugify.slugify(row["nombre_centro"]) == slugNameCentro_de_costo
                for row in data
            )

            if exists:
                return {
                    "error": f"El centro de costo ya existe para ese departamento: {nombre_centro} en departamento ID {idDepartamento}"
                }

            cursor = db.connection.cursor()
            
            query = """
                INSERT INTO turnos_centro_de_costo(nombre_centro, idDepartamento)
                VALUES (%s, %s)
                """
            
            cursor.execute(query, (nombre_centro, idDepartamento,))
            
            db.connection.commit()

            newCentro_de_costo = {
                "idCentro": cursor.lastrowid, 
                "nombre_centro": nombre_centro,          
                "idDepartamento": idDepartamento,          
            }

            return {"mensaje": f"Línea creada correctamente. ID: {newCentro_de_costo['idCentro']}, Nombre: {newCentro_de_costo['nombre_centro']}, idDepartamento: {newCentro_de_costo['idDepartamento']}"}

        
        except Exception as ex:
            db.connection.rollback()
            
            return {"error": f"No se pudo crear centro de costo en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def updateCentro_de_costo(db, idCentro, nombre_centro, idDepartamento):
        cursor = None

        try: 
            data = Centro_de_costoRepository.getCentros_de_costo(db)
            slugNameCentro_de_costo = Slugify.slugify(nombre_centro)
            idDepartamento = int(idDepartamento)

            """  Row[2] is the idDepartamento an row[1] es el nombre_centro """
            exists = any(
                int(row["idDepartamento"]) == idDepartamento and slugNameCentro_de_costo == Slugify.slugify(row["nombre_centro"]) and idCentro != int(row["idCentro"])
                for row in data
            )

            if exists:
                return {
                    "error": f"El centro de costo ya existe para ese departamento: {nombre_centro} en departamento ID {idDepartamento}"
                }

            cursor = db.connection.cursor()
            
            query = """
                UPDATE turnos_centro_de_costo SET nombre_centro = %s, idDepartamento = %s
                WHERE idCentro = %s
                """
            
            cursor.execute(query, (nombre_centro, idDepartamento, idCentro))
            
            db.connection.commit()

            editedCentro_de_costo = {
                "idCentro": idCentro, 
                "nombre_centro": nombre_centro, 
                "idDepartamento": idDepartamento,          
            }

            return {"mensaje": f"Línea modificada correctamente. ID: {editedCentro_de_costo['idCentro']}, Nombre: {editedCentro_de_costo['nombre_centro']}, idDepartamento: {editedCentro_de_costo['idDepartamento']}"}

        except Exception as ex:
            db.connection.rollback()
                        
            return {"error": f"No se pudo modificar centro de costo en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
        
    @staticmethod
    def deleteCentro_de_costo(db, idCentro):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            DELETE FROM turnos_centro_de_costo
            WHERE idCentro = %s
            """

            cursor.execute(query, (idCentro,))
            db.connection.commit()
            
            return {"mensaje": "Centro de costo eliminado."}
        
        except Exception as ex:
            db.connection.rollback()
            return {"error": f"No se pudo eliminar centro de costo en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()