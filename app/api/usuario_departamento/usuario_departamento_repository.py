import MySQLdb


class Usuario_Departamento_Repository:
    @staticmethod
    def getUsuario_Departamentos(db):
        cursor = None
        
        try: 
            cursor = db.connection.cursor(MySQLdb.cursors.DictCursor)

            query = """
            SELECT * 
            FROM turnos_usuario_departamento
            """
            cursor.execute(query)

            usuario_departamentos = cursor.fetchall()

            return usuario_departamentos
        
        except Exception as ex:
            return {"error": f"No se pueden listar los usuario_departamentos en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def createUsuario_Departamento(db, idUsuario, idDepartamento):
        cursor = None

        try:
            data = Usuario_Departamento_Repository.getUsuario_Departamentos(db)
            idUsuario = int(idUsuario)
            idDepartamento = int(idDepartamento)

            exists = any(
                int(row["idUsuario"]) == idUsuario and int(row["idDepartamento"]) == idDepartamento
                for row in data
            )

            if exists:
                return {
                    "error": f"El usuario ya puede ver ese departamento."
                }

            cursor = db.connection.cursor()
            
            query = """
                INSERT INTO turnos_usuario_departamento(idUsuario, idDepartamento)
                VALUES (%s, %s)
                """
            cursor.execute(query, (idUsuario, idDepartamento,))
            
            db.connection.commit()

            newUsuario_Departamento = {
                "idUsuario": idUsuario, 
                "idDepartamento": idDepartamento,          
            }

            return {"mensaje": f"Usuario_Departamento creado correctamente. ID: {newUsuario_Departamento['idUsuario']}, Rol: {newUsuario_Departamento['idDepartamento']}"}

        
        except Exception as ex:
            db.connection.rollback()
            
            return {"error": f"No se pudo crear usuario_departamento en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def create_usuario_departamento_con_duplicados(db, idUsuario, idDepartamento):
        cursor = None
        
        try:
            cursor = db.connection.cursor()
            
            query = """
                INSERT IGNORE INTO turnos_usuario_departamento (idUsuario, idDepartamento)
                VALUES (%s, %s);
                """
            cursor.execute(query, (idUsuario, idDepartamento,))
            
            db.connection.commit()

            return {
                "idUsuario": idUsuario,          
                "idDepartamento": idDepartamento, 
            }
        
        except Exception as ex:
            db.connection.rollback()
            
            raise Exception(f"No se pudo crear usuario_departamento en repositorio: {str(ex)}")

        finally:
            if cursor:
                cursor.close()

    @staticmethod
    def updateUsuario_Departamento(db, idUsuario, idDepartamento):
        cursor = None

        try: 
            data = Usuario_Departamento_Repository.getUsuario_Departamentos(db)
            idUsuario = int(idUsuario)
            idDepartamento = int(idDepartamento)

            exists = any(
                int(row["idUsuario"]) == idUsuario and int(row["idDepartamento"]) == idDepartamento
                for row in data
            )

            if exists:
                return {
                    "error": f"El usuario ya puede ver ese departamento."
                }

            cursor = db.connection.cursor()
            
            query = """
                UPDATE turnos_usuario_departamento SET idDepartamento = %s
                WHERE idUsuario = %s
                """
            
            cursor.execute(query, (idDepartamento, idUsuario))
            
            db.connection.commit()

            editedUsuario_Departamento = {
                "idUsuario": idUsuario, 
                "idDepartamento": idDepartamento, 
            }

            return {"mensaje": f"Usuario_Departamento_ modificado correctamente. ID: {editedUsuario_Departamento['idUsuario']}, Rol: {editedUsuario_Departamento['idDepartamento']}"}

        except Exception as ex:
            db.connection.rollback()
                        
            return {"error": f"No se pudo modificar usuario_departamento en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()
        
    @staticmethod
    def deleteUsuario_Departamento(db, idUsuario, idDepartamento):
        cursor = None

        try:
            cursor = db.connection.cursor()

            query = """
            DELETE FROM turnos_usuario_departamento
            WHERE idUsuario = %s AND idDepartamento = %s
            """

            cursor.execute(query, (idUsuario, idDepartamento, ))
            db.connection.commit()
            
            return {"mensaje": "Usuario_Departamento eliminado."}
        
        except Exception as ex:
            db.connection.rollback()
            return {"error": f"No se pudo eliminar usuario_departamento en repositorio: {str(ex)}"}

        finally:
            if cursor:
                cursor.close()