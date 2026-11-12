class Autorizacion():
    def __init__(self, idAutorizacion, idEmpleado, fecha_registro, autorizado_por_supervisor, observacion_autorizacion, fecha_autorizacion, idUsuario_autorizacion):
        self.idAutorizacion = idAutorizacion
        self.idEmpleado = idEmpleado
        self.fecha_registro = fecha_registro
        self.autorizado_por_supervisor = autorizado_por_supervisor
        self.observacion_autorizacion = observacion_autorizacion
        self.fecha_autorizacion = fecha_autorizacion
        self.idUsuario_autorizacion = idUsuario_autorizacion
        