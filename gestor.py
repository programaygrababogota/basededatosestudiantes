"""Administra los datos del sistema usando diccionarios y listas."""

from excepciones import NoEncontrado, RegistroDuplicado
from modelos import Asignatura, Calificacion, Estudiante


class GestorAcademico:
    def __init__(self) -> None:
        self._estudiantes: dict[str, Estudiante] = {}   # cédula -> estudiante
        self._asignaturas: dict[str, Asignatura] = {}   # código -> asignatura

    # ── Estudiantes ───────────────────────────────────────────
    def registrar_estudiante(self, estudiante: Estudiante) -> None:
        if estudiante.cedula in self._estudiantes:
            raise RegistroDuplicado(f"Ya existe un estudiante con cédula {estudiante.cedula}.")
        self._estudiantes[estudiante.cedula] = estudiante

    def buscar_estudiante(self, cedula: str) -> Estudiante:
        if cedula not in self._estudiantes:
            raise NoEncontrado(f"No existe un estudiante con cédula {cedula}.")
        return self._estudiantes[cedula]

    def listar_estudiantes(self) -> list[Estudiante]:
        return list(self._estudiantes.values())

    # ── Asignaturas ───────────────────────────────────────────
    def registrar_asignatura(self, asignatura: Asignatura) -> None:
        if asignatura.codigo in self._asignaturas:
            raise RegistroDuplicado(f"Ya existe una asignatura con código {asignatura.codigo}.")
        self._asignaturas[asignatura.codigo] = asignatura

    def buscar_asignatura(self, codigo: str) -> Asignatura:
        if codigo not in self._asignaturas:
            raise NoEncontrado(f"No existe una asignatura con código {codigo}.")
        return self._asignaturas[codigo]

    def listar_asignaturas(self) -> list[Asignatura]:
        return list(self._asignaturas.values())

    # ── Calificaciones ────────────────────────────────────────
    def registrar_calificacion(self, cedula: str, codigo: str, nota: float) -> None:
        estudiante = self.buscar_estudiante(cedula)
        asignatura = self.buscar_asignatura(codigo)
        if any(c.asignatura.codigo == codigo for c in estudiante.calificaciones):
            raise RegistroDuplicado(
                f"{estudiante.nombre} ya tiene nota en {asignatura.nombre}."
            )
        estudiante.agregar_calificacion(Calificacion(asignatura, nota))
