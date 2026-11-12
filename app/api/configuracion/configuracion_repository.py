import MySQLdb

from app.extensions.slugify import Slugify

class ConfiguracionRepository:
    @staticmethod
    def getConfiguracionById(db, idConfiguracion):
        cursor = None

        try:
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT *
            FROM turnos_configuracion
            WHERE idConfiguracion = %s
            """

            cursor.execute(query, (idConfiguracion,))
            configuracion = cursor.fetchone()

            return configuracion
        
        except Exception as ex:
            raise Exception(f"No se pudo obtener el Configuracion en el repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    def getConfiguracionByCategoria(db, categoria_configuracion):
        cursor = None

        try:
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT *
            FROM turnos_configuracion
            WHERE categoria_configuracion = %s
            """

            cursor.execute(query, (categoria_configuracion,))
            configuraciones = cursor.fetchall()

            return configuraciones
        
        except Exception as ex:
            raise(f"No se puede encontrar por nombre en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def getConfiguraciones(db):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT * 
            FROM turnos_configuracion
            """
            cursor.execute(query)

            configuraciones = cursor.fetchall()

            return configuraciones
        
        except Exception as ex:
            raise Exception(f"No se pueden listar los configuraciones en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def getConfiguracionesByClave(db, clave_configuracion):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT * 
            FROM turnos_configuracion
            WHERE clave_configuracion = %s
            ORDER BY clave_configuracion
            """
            cursor.execute(query, (clave_configuracion,))

            configuraciones = cursor.fetchall()

            return configuraciones
        
        except Exception as ex:
            raise Exception (f"No se pueden listar los configuraciones en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def createConfiguracion(db, categoria_configuracion, clave_configuracion, valor_configuracion, tipo_configuracion, descripcion_configuracion):
        cursor = None

        try:
            data = ConfiguracionRepository.getConfiguraciones(db)
            slugClave = Slugify.slugify(clave_configuracion)

            exists = any(
                Slugify.slugify(row["clave_configuracion"]) == slugClave
                for row in data
            )

            if exists:
                return {
                    "error": f"La clave_configuracion de la configuración ya existe."
                }

            cursor = db.connection.cursor()
            
            query = """
                INSERT INTO turnos_configuracion(categoria_configuracion, clave_configuracion, valor_configuracion, tipo_configuracion, descripcion_configuracion)
                VALUES (%s, %s, %s, %s, %s)
                """
            cursor.execute(query, (categoria_configuracion, clave_configuracion, valor_configuracion, tipo_configuracion, descripcion_configuracion,))
            
            db.connection.commit()

            newConfiguracion = {
                "idConfiguracion": cursor.lastrowid,
                "categoria_configuracion": categoria_configuracion,
                "clave_configuracion": clave_configuracion,
                "valor_configuracion": valor_configuracion,
                "tipo_configuracion": tipo_configuracion,
                "descripcion_configuracion": descripcion_configuracion,
            }

            return newConfiguracion

        
        except Exception as ex:
            db.connection.rollback()
            
            raise Exception(f"No se pudo crear configuracion en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def updateConfiguracion(db, idConfiguracion, categoria_configuracion, clave_configuracion, valor_configuracion, tipo_configuracion, descripcion_configuracion):
        cursor = None

        try: 
            data = ConfiguracionRepository.getConfiguraciones(db)
            idConfiguracionData = int(idConfiguracion)
            slugClave = Slugify.slugify(clave_configuracion)

            exists = any(
                Slugify.slugify(row["clave_configuracion"]) == slugClave
                and int(row["idConfiguracion"]) != idConfiguracionData
                for row in data
            )

            if exists:
                return {
                    "error": f"La clave_configuracion de la configuración ya existe."
                }

            cursor = db.connection.cursor()
            
            query = """
                UPDATE turnos_configuracion SET categoria_configuracion = %s, clave_configuracion = %s, valor_configuracion = %s, tipo_configuracion = %s, descripcion_configuracion = %s
                WHERE idConfiguracion = %s
                """
            
            cursor.execute(query, (categoria_configuracion, clave_configuracion, valor_configuracion, tipo_configuracion, descripcion_configuracion, idConfiguracion))
            
            db.connection.commit()

            editedConfiguracion = {
                "idConfiguracion": idConfiguracion,
                "categoria_configuracion": categoria_configuracion,
                "clave_configuracion": clave_configuracion,
                "valor_configuracion": valor_configuracion,
                "tipo_configuracion": tipo_configuracion,
                "descripcion_configuracion": descripcion_configuracion,       
            }

            return editedConfiguracion

        except Exception as ex:
            db.connection.rollback()
                        
            raise Exception(f"No se pudo modificar configuracion en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()
        
    @staticmethod
    def deleteConfiguracion(db, idConfiguracion):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            DELETE FROM turnos_configuracion
            WHERE idConfiguracion = %s
            """

            cursor.execute(query, (idConfiguracion,))
            db.connection.commit()
            
            return {"mensaje": "Configuracion eliminada."}
        
        except Exception as ex:
            db.connection.rollback()
            raise Exception(f"No se pudo eliminar configuracion en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()