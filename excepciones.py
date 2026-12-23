"""
Excepciones propias del sistema académico.

[Tema 1.2 · Excepciones en entornos orientados a objetos]
Las excepciones también son clases: forman una jerarquía con herencia.
El menú captura solo ErrorSistemaAcademico y con eso atrapa todas las hijas.
"""


class ErrorSistemaAcademico(Exception):
    """Base de todos los errores del sistema."""


class RegistroDuplicado(ErrorSistemaAcademico):
    """Se intenta registrar algo que ya existe."""


class NotaFueraDeRango(ErrorSistemaAcademico):
    """La nota no está entre 0.0 y 5.0."""


class NoEncontrado(ErrorSistemaAcademico):
    """Se consulta un estudiante o asignatura que no existe."""


class DatoInvalido(ErrorSistemaAcademico):
    """Se elige una opción que no existe (por ejemplo, un tipo de estudiante)."""
