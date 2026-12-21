"""Clases del dominio: asignaturas, calificaciones y estudiantes."""

from abc import ABC, abstractmethod

from excepciones import NotaFueraDeRango

NOTA_MINIMA = 0.0
NOTA_MAXIMA = 5.0


class Asignatura:
    def __init__(self, codigo: str, nombre: str, creditos: int) -> None:
        self.codigo = codigo
        self.nombre = nombre
        self.creditos = creditos

    def __str__(self) -> str:
        return f"{self.codigo} - {self.nombre} ({self.creditos} créditos)"


class Calificacion:
    def __init__(self, asignatura: Asignatura, nota: float) -> None:
        if not NOTA_MINIMA <= nota <= NOTA_MAXIMA:
            raise NotaFueraDeRango(
                f"La nota {nota} debe estar entre {NOTA_MINIMA} y {NOTA_MAXIMA}."
            )
        self.asignatura = asignatura
        self.nota = nota

    def __str__(self) -> str:
        return f"{self.asignatura.nombre}: {self.nota:.1f}"


class Estudiante(ABC):
    """Clase abstracta: define lo común a todos los estudiantes."""

    def __init__(self, cedula: str, nombre: str, correo_personal: str) -> None:
        self.cedula = cedula
        self.nombre = nombre
        self.correo_personal = correo_personal
        self.calificaciones: list[Calificacion] = []

    def agregar_calificacion(self, calificacion: Calificacion) -> None:
        self.calificaciones.append(calificacion)

    def promedio(self) -> float:
        if not self.calificaciones:
            return 0.0
        return sum(c.nota for c in self.calificaciones) / len(self.calificaciones)

    def estado(self) -> str:
        # Polimorfismo: cada subclase define su propia nota mínima.
        return "Aprobado" if self.promedio() >= self.nota_minima() else "Reprobado"

    @abstractmethod
    def nota_minima(self) -> float: ...

    @abstractmethod
    def tipo(self) -> str: ...

    def __str__(self) -> str:
        return f"[{self.tipo()}] {self.cedula} - {self.nombre} ({self.correo_personal})"


class EstudianteRegular(Estudiante):
    def nota_minima(self) -> float:
        return 3.0

    def tipo(self) -> str:
        return "Regular"


class EstudianteBecado(Estudiante):
    def nota_minima(self) -> float:
        return 3.5

    def tipo(self) -> str:
        return "Becado"
