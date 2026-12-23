"""Clases del dominio: asignaturas, calificaciones y estudiantes."""

from __future__ import annotations

from abc import ABC, abstractmethod

from comportamiento import ESTRATEGIAS_PROMEDIO
from configuracion import Configuracion
from excepciones import NotaFueraDeRango, RegistroDuplicado
from interfaces import EstrategiaPromedio


class Asignatura:
    def __init__(self, codigo: str, nombre: str, creditos: int) -> None:
        self.codigo = codigo
        self.nombre = nombre
        self.creditos = creditos

    def __str__(self) -> str:
        return f"{self.codigo} - {self.nombre} ({self.creditos} créditos)"


class Calificacion:
    def __init__(self, asignatura: Asignatura, nota: float) -> None:
        config = Configuracion()  # [Tema 4.2 · Singleton] siempre la misma instancia
        if not config.nota_minima <= nota <= config.nota_maxima:
            raise NotaFueraDeRango(
                f"La nota {nota} debe estar entre {config.nota_minima} y {config.nota_maxima}."
            )
        self.asignatura = asignatura
        self.nota = nota

    def __str__(self) -> str:
        return f"{self.asignatura.nombre}: {self.nota:.1f}"


class Estudiante(ABC):
    """
    [Tema 2.1 · Clase abstracta] Comparte código (promedio, estado) y obliga a
    las hijas a definir nota_minima() y tipo(). Ver la diferencia con las
    interfaces en interfaces.py.
    """

    def __init__(self, cedula: str, nombre: str, correo_personal: str) -> None:
        self.cedula = cedula
        self.nombre = nombre
        self.correo_personal = correo_personal
        # [Tema 3.1 · Lista] Conserva las calificaciones en orden de registro
        self.calificaciones: list[Calificacion] = []
        # [Tema 3.1 · Conjunto] Códigos ya calificados: verifica duplicados en O(1)
        self._codigos_calificados: set[str] = set()

    def agregar_calificacion(self, calificacion: Calificacion) -> None:
        # [Tema 1.1 · Cohesión] El estudiante valida sus propias calificaciones
        # (antes lo hacía el gestor).
        codigo = calificacion.asignatura.codigo
        if codigo in self._codigos_calificados:
            raise RegistroDuplicado(
                f"{self.nombre} ya tiene nota en {calificacion.asignatura.nombre}."
            )
        self.calificaciones.append(calificacion)
        self._codigos_calificados.add(codigo)

    def quitar_calificacion(self, codigo: str) -> None:
        self.calificaciones = [c for c in self.calificaciones if c.asignatura.codigo != codigo]
        self._codigos_calificados.discard(codigo)

    def promedio(self, estrategia: EstrategiaPromedio | None = None) -> float:
        # [Tema 4.4 · Strategy] El cálculo se delega a una estrategia intercambiable.
        if estrategia is None:
            estrategia = ESTRATEGIAS_PROMEDIO[Configuracion().estrategia_promedio]
        return estrategia(self.calificaciones)

    def estado(self) -> str:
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
