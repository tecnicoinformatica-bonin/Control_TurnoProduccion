import MySQLdb

from app.extensions.slugify import Slugify

class RolRepository:
    @staticmethod
    def getRolById(db, id):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT *
            FROM turnos_rol
            WHERE idRol = %s
            """

            cursor.execute(query, (id,))
            rol = cursor.fetchone()

            return rol
        
        except Exception as ex:
            return {"error": f"No se pudo obtener el rol en el repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()

    def getRolByName(db, nombre_rol):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            SELECT *
            FROM turnos_rol
            WHERE nombre_rol = %s
            """

            cursor.execute(query, (nombre_rol,))
            roles = cursor.fetchall()

            return roles
        
        except Exception as ex:
            return {"error": f"No se puede encontrar por nombre_rol en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def getRoles(db):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT * 
            FROM turnos_rol
            """
            cursor.execute(query)

            roles = cursor.fetchall()

            return roles
        
        except Exception as ex:
            raise Exception(f"No se pueden listar los roles en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def get_roles_por_usuario(db, idUsuario):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT
                tr.idRol,
                tr.nombre_rol ,
                tr.descripcion_rol,
                CASE
                    WHEN tur.idRol IS NOT NULL THEN 1
                    ELSE 0
                END AS asignado
            FROM turnos_rol tr
            LEFT JOIN turnos_usuario_rol tur
                ON tr.idRol = tur.idRol 
                AND tur.idUsuario = %s
            ORDER BY tr.nombre_rol;
            """
            cursor.execute(query, (idUsuario,))

            return cursor.fetchall()
        
        except Exception as ex:
            raise Exception(f"No se pueden listar los roles en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def createRol(db, nombre_rol, descripcion_rol):
        cursor = None

        try:
            data = RolRepository.getRoles(db)
            slugNombre = Slugify.slugify(nombre_rol)

            """  Row[2] is the descripcion_rol an row[1] es el rol """
            exists = any(
                Slugify.slugify(row["nombre_rol"]) == slugNombre
                for row in data
            )

            if exists:
                return {
                    "error": f"El rol {nombre_rol} ya existe."
                }

            cursor = db.connection.cursor()
            
            query = """
                INSERT INTO turnos_rol(nombre_rol, descripcion_rol)
                VALUES (%s, %s)
                """
            cursor.execute(query, (nombre_rol, descripcion_rol,))
            
            db.connection.commit()

            newRol = {
                "idRol": cursor.lastrowid, 
                "nombre_rol": nombre_rol,          
                "descripcion_rol": descripcion_rol,          
            }

            return {"mensaje": f"Rol creado correctamente. ID: {newRol['idRol']}, Nombre: {newRol['nombre_rol']}, descripcion_rol: {newRol['descripcion_rol']}"}

        
        except Exception as ex:
            db.connection.rollback()
            
            return {"error": f"No se pudo crear rol en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def updateRol(db, idRol, nombre_rol, descripcion_rol):
        cursor = None

        try: 
            data = RolRepository.getRoles(db)
            slugNombre = Slugify.slugify(nombre_rol)

            exists = any(
                Slugify.slugify(row["nombre_rol"]) == slugNombre 
                and int(row["idRol"]) != int(idRol)
                for row in data
            )

            if exists:
                return {
                    "error": f"El rol {nombre_rol} ya existe"
                }

            cursor = db.connection.cursor()
            
            query = """
                UPDATE turnos_rol SET nombre_rol = %s, descripcion_rol = %s
                WHERE idRol = %s
                """
            
            cursor.execute(query, (nombre_rol, descripcion_rol, idRol))
            
            db.connection.commit()

            editedRol = {
                "idRol": idRol, 
                "nombre_rol": nombre_rol, 
                "descripcion_rol": descripcion_rol,          
            }

            return {"mensaje": f"Rol modificado correctamente. ID: {editedRol['idRol']}, Nombre: {editedRol['nombre_rol']}, descripcion_rol: {editedRol['descripcion_rol']}"}

        except Exception as ex:
            db.connection.rollback()
                        
            return {"error": f"No se pudo modificar rol en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
        
    @staticmethod
    def deleteRol(db, idRol):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            DELETE FROM turnos_rol
            WHERE idRol = %s
            """

            cursor.execute(query, (idRol,))
            db.connection.commit()
            
            return {"mensaje": "Rol eliminado."}
        
        except Exception as ex:
            db.connection.rollback()
            print(ex)
            return {"error": f"No se pudo eliminar rol en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()