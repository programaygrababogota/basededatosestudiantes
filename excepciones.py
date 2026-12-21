"""Excepciones propias del sistema académico."""


class ErrorSistemaAcademico(Exception):
    """Base de todos los errores del sistema."""


class RegistroDuplicado(ErrorSistemaAcademico):
    """Se intenta registrar algo que ya existe."""


class NotaFueraDeRango(ErrorSistemaAcademico):
    """La nota no está entre 0.0 y 5.0."""


class NoEncontrado(ErrorSistemaAcademico):
    """Se consulta un estudiante o asignatura que no existe."""
