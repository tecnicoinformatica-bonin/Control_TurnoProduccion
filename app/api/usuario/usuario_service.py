from datetime import datetime

from flask import redirect, session, url_for
from werkzeug.security import check_password_hash
from flask_login import current_user, login_user

from app.api.departamento.departamento_service import Departamento_Service
from app.api.usuario.usuario_repository import UsuarioRepository
from app.api.usuario.usuario_model import Usuario_Logging

class Usuario_Service():
   @staticmethod
   def getUsuarios_service(db):
      try:
         data = UsuarioRepository.getUsuarios(db)
         usuarios = []
         for row in data:
            usuario =  {
               "idUsuario": row[0],
               "username": row[1],
               "nombre_usuario": row[2],
               "activo": row[4],
               "scope_departamentos_global": row[5],
               "scope_permisos_global": row[6],
               "cambiar_password": row[7],
            }
            usuarios.append(usuario)

         return usuarios
      except Exception as ex:
         return {"error": f"No se puede listar los usuarios. {ex}"}
      
   @staticmethod
   def get_usuarios_details_service(db):
      try:
         data = UsuarioRepository.get_usuarios_details(db)
         usuarios = []
         for row in data:
            usuario =  {
               "idUsuario": row["idUsuario"],
               "username": row["username"],
               "nombre_usuario": row["nombre_usuario"],
               "activo": "Sí" if row["activo"] == 1 else "No",
               "scope_departamentos_global": "Sí" if row["scope_departamentos_global"] == 1 else "No",
               "scope_permisos_global": "Sí" if row["scope_permisos_global"] == 1 else "No",
               "cambiar_password": "Sí" if row["cambiar_password"] == 1 else "No",
            }
            usuarios.append(usuario)

         return usuarios
      except Exception as ex:
         raise Exception(f"No se puede listar los usuarios. {str(ex)}")
      
   @staticmethod
   def get_usuarios_by_department_assigned_service(db, idDepartamento):
      try:
         data = UsuarioRepository.get_usuarios_by_department_assigned(db, idDepartamento)
         usuarios = []
         
         for row in data:
            usuario = {
               "idUsuario": row["idUsuario"],
               "nombre_usuario": row["nombre_usuario"],
            }
            usuarios.append(usuario)
         
         return usuarios
      
      except Exception as ex:
         raise Exception(f"No se pudo obtener en el servicio. {str(ex)}")
      
   @staticmethod
   def getUsuarioById_service(db, idUsuario):
      try:
         data = UsuarioRepository.getUsuarioById(db, idUsuario)
         usuario =  {
            "idUsuario": data["idUsuario"],
            "username": data["username"],
            "nombre_usuario": data["nombre_usuario"],
            "activo": data["activo"],
            "scope_departamentos_global": data["scope_departamentos_global"],
            "scope_permisos_global": data["scope_permisos_global"],
            "cambiar_password": data["cambiar_password"],
         }

         return usuario
      except Exception as ex:
         raise Exception(f"No se puede listar los usuarios. {str(ex)}")
      
   @staticmethod
   def createUsuario_service(db, data):
      try:
         username = data.get("username")
         nombre_usuario = data.get("nombre_usuario")
         password = data.get("password")
         activo = bool(data.get("activo"))
         scope_departamentos_global = bool(data.get("scope_departamentos_global"))
         scope_permisos_global = bool(data.get("scope_permisos_global"))
         
         if not username or not password:
            return {"error": "Nombre de usuario y contraseña son obligatorios"}, 400
         
         return UsuarioRepository.createUsuario(db, username, nombre_usuario, password, activo, scope_departamentos_global, scope_permisos_global)
         
      except Exception as ex:
         raise Exception(f"No se pudo crear el usuario. {str(ex)}")

   @staticmethod
   def updateUsuario_service(db, data):
      try:
         idUsuario = data.get("idUsuario")
         nombre_usuario = data.get("nombre_usuario")
         activo = bool(data.get("activo"))
         scope_departamentos_global = bool(data.get("scope_departamentos_global"))
         scope_permisos_global = bool(data.get("scope_permisos_global"))
         
         required_fields = {
                  "idUsuario": idUsuario, 
                  "nombre_usuario": nombre_usuario,
                  "activo": activo,
                  "scope_departamentos_global": scope_departamentos_global,
                  "scope_permisos_global": scope_permisos_global,
               }
         
         missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

         if missing_fields:
               return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
         
         return UsuarioRepository.updateUsuario(db, idUsuario, nombre_usuario, activo, scope_departamentos_global, scope_permisos_global)
      
      except Exception as ex:
         raise Exception(f"No se pudo actualizar el usuario. {str(ex)}")
      
   @staticmethod
   def updatePassword_service(db, data):
      try:
         idUsuario = data.get("idUsuario")
         password = data.get("password")
         confirmedPassword = data.get("confirmedPassword")
         
         required_fields = {
                  "idUsuario": idUsuario, 
                  "password": password, 
                  "confirmedPassword": confirmedPassword, 
               }
         
         missing_fields = [key for key, value in required_fields.items() if value is None or value == ""]

         if missing_fields:
               return {"error": f"Faltan campos obligatorios: {', '.join(missing_fields)}"}
         
         if password != confirmedPassword:
            return {"error": f"Las contraseñas no son iguales."}
         
         resultado = UsuarioRepository.updatePassword(db, idUsuario, password)
         
         if not "error" in resultado:
            cambiar_password = 0 if current_user.cambiar_password == 1 else 1
            UsuarioRepository.change_status_cambiar_password(db, idUsuario, cambiar_password)
         
         return {
            "mensaje": "Contraseña cambiada correctamente",
            "resultado": resultado
         }
      
      except Exception as ex:
         return {"error": f"No se pudo modificar la contraseña. {ex}"}
      
   @staticmethod
   def deleteUsuario_service(db, data):
      try:
         idUsuario = data.get("idUsuario")
         
         if not idUsuario:
               return {"error": "ID de la usuario es requerido."}
         
         return UsuarioRepository.deleteUsuario(db, idUsuario)
      
      except Exception as ex:
         return {"error": f"No se pudo eliminar la usuario. {ex}"}   

   @staticmethod
   def login_service(db, data):
      username = data.get("username")
      password = data.get("password")

      if not username or not password:
         return {"error": "Usuario y contraseña requeridos", "status": 400}
         
      usuario = UsuarioRepository.getUsuarioByUsername(db, username)

      if not usuario:
         return {"error": f"Usuario {username} no existe", "status": 404}
      
      idUsuarioEncontrado = usuario["idUsuario"]
         
      permisos = UsuarioRepository.getUserPermissionsById(db, idUsuarioEncontrado)
      roles_usuario = UsuarioRepository.getUserRolesById(db, idUsuarioEncontrado)

      if usuario["scope_departamentos_global"] == 1 or usuario["scope_departamentos_global"] == True:
         departamentos = Departamento_Service.getDepartamentos_aplica_horas_extra_service(db)
      else:
         departamentos = UsuarioRepository.getUserDepartmentsById(db, idUsuarioEncontrado)

      usuarioALoguear = Usuario_Logging(
         usuario["idUsuario"],
         usuario["username"],
         usuario["nombre_usuario"],
         usuario["activo"],
         roles_usuario,
         permisos,
         departamentos,
         usuario["scope_departamentos_global"],
         usuario["scope_permisos_global"],
         usuario["cambiar_password"]
         )
         
      if not usuarioALoguear.activo:
         return {"error": "Usuario inactivo.", "status": 403}
         
      if not check_password_hash(usuario["password_hash"], password):
         return {"error": "Contraseña incorrecta.", "status": 401}
      
      # if usuario["cambiar_password"] == 1:
      #    return redirect(url_for(
      #       "usuario_template.change_password",
      #       username = usuario["username"]
      #    ))
         
      if usuarioALoguear:
         login_user(usuarioALoguear)

      session['ultima_actividad'] = datetime.now().isoformat()
      session.permanent = True
         
      return {
            "idUsuario": usuarioALoguear.id,
            "username": usuarioALoguear.username,
            "nombre_usuario": usuarioALoguear.nombre_usuario,
            "activo": usuarioALoguear.activo,
            "cambiar_password": usuarioALoguear.cambiar_password,
         }
   
   @staticmethod
   def getUsuario_login_service(db, idUsuario):

      if not idUsuario:
         return None

      usuario = UsuarioRepository.getUsuarioById(db, idUsuario)

      if not usuario:
         return None

      idUsuarioEncontrado = usuario["idUsuario"]

      permisos = UsuarioRepository.getUserPermissionsById(db, idUsuarioEncontrado)
      roles = UsuarioRepository.getUserRolesById(db, idUsuarioEncontrado)
      
      if usuario["scope_departamentos_global"] == 1 or usuario["scope_departamentos_global"] == True:
         departamentos = Departamento_Service.getDepartamentos_aplica_horas_extra_service(db)
      else:
         departamentos = UsuarioRepository.getUserDepartmentsById(db, idUsuarioEncontrado)
      
      user = Usuario_Logging(
         usuario["idUsuario"],
         usuario["username"],
         usuario["nombre_usuario"],
         usuario["activo"],
         roles,
         permisos,
         departamentos,
         usuario["scope_departamentos_global"],
         usuario["scope_permisos_global"],
         usuario["cambiar_password"],
      )

      return user