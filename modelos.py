class Asignatura: 
    def __init__(self, codigo: str, nombre: str, creditos: int) -> None:
        self.codigo=codigo
        self.nombre=nombre
        self.creditos=creditos
        
class calificacion:
    pass

class Estudiante: 
    def __init__(self, cedula: int, nombre: str, correoPersonal: str) -> None:
            self.cedula=cedula
            self.nombre=nombre
            self.correoPersonal=correoPersonal
