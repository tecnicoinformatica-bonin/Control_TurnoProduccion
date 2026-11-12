from flask_login import UserMixin

class Usuario():
    def __init__(self, idUsuario, username, nombre_usuario, password_hash, activo, scope_departamentos_global, scope_permisos_global, cambiar_password):
        self.idUsuario = idUsuario
        self.username = username
        self.nombre_usuario = nombre_usuario
        self.password_hash = password_hash
        self.activo = activo
        self.scope_departamentos_global = scope_departamentos_global
        self.scope_permisos_global = scope_permisos_global
        self.cambiar_password = cambiar_password

class Usuario_Logging(UserMixin):
    def __init__(self, idUsuario, username, nombre_usuario, activo, roles, permisos, departamentos, scope_departamentos_global, scope_permisos_global, cambiar_password):
        self.id = idUsuario
        self.username = username
        self.nombre_usuario = nombre_usuario
        self.activo = activo
        self.roles = roles
        self.permisos = permisos
        self.departamentos = departamentos
        self.scope_departamentos_global = scope_departamentos_global
        self.scope_permisos_global = scope_permisos_global
        self.cambiar_password = cambiar_password

    def tiene_rol(self, rol):
        return rol in self.roles

    def tiene_permiso(self, permiso):
        if self.scope_permisos_global:
            return True

        return permiso in self.permisos
    
    def puede_ver_departamento(self, idDepartamento):
        if self.scope_departamentos_global:
            return True
        
        return any(
            d["idDepartamento"] == idDepartamento
            for d in self.departamentos
        )
