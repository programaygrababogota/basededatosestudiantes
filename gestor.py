"""Administra los datos del sistema."""

from __future__ import annotations

from excepciones import NoEncontrado, RegistroDuplicado
from interfaces import Observador, Repositorio
from modelos import Asignatura, Calificacion, Estudiante


class GestorAcademico:
    """
    [Tema 2.2 · Dependencia inversa] Recibe los repositorios desde afuera y
    depende de la interfaz Repositorio, no de un dict concreto. Se podrían
    cambiar por una base de datos sin tocar esta clase.
    [Tema 4.4 · Observer] Sujeto observado: avisa a sus observadores de cada cambio.
    """

    def __init__(
        self,
        estudiantes: Repositorio[Estudiante],
        asignaturas: Repositorio[Asignatura],
    ) -> None:
        self._estudiantes = estudiantes
        self._asignaturas = asignaturas
        self._observadores: list[Observador] = []
        # [Tema 3.1 · Pila] Registro de calificaciones para deshacer: el último
        # en entrar es el primero en salir (LIFO) con append() y pop().
        self._pila_deshacer: list[tuple[str, str]] = []

    # [Tema 4.4 · Observer] Suscripción y notificación
    def suscribir(self, observador: Observador) -> None:
        self._observadores.append(observador)

    def _notificar(self, evento: str, detalle: str) -> None:
        for observador in self._observadores:
            observador.actualizar(evento, detalle)

    # [Tema 1.1 · Reutilización] Estos dos métodos sirven para cualquier repositorio.
    def _registrar(self, repositorio: Repositorio, clave: str, elemento, error: str) -> None:
        if repositorio.contiene(clave):
            raise RegistroDuplicado(error)
        repositorio.agregar(clave, elemento)

    def _buscar(self, repositorio: Repositorio, clave: str, error: str):
        elemento = repositorio.obtener(clave)
        if elemento is None:
            raise NoEncontrado(error)
        return elemento

    # Estudiantes
    def registrar_estudiante(self, estudiante: Estudiante) -> None:
        self._registrar(
            self._estudiantes, estudiante.cedula, estudiante,
            f"Ya existe un estudiante con cédula {estudiante.cedula}.",
        )
        self._notificar("Estudiante registrado", estudiante.nombre)

    def buscar_estudiante(self, cedula: str) -> Estudiante:
        return self._buscar(
            self._estudiantes, cedula, f"No existe un estudiante con cédula {cedula}."
        )

    def listar_estudiantes(self) -> list[Estudiante]:
        return self._estudiantes.listar()

    # Asignaturas
    def registrar_asignatura(self, asignatura: Asignatura) -> None:
        self._registrar(
            self._asignaturas, asignatura.codigo, asignatura,
            f"Ya existe una asignatura con código {asignatura.codigo}.",
        )
        self._notificar("Asignatura registrada", asignatura.nombre)

    def buscar_asignatura(self, codigo: str) -> Asignatura:
        return self._buscar(
            self._asignaturas, codigo, f"No existe una asignatura con código {codigo}."
        )

    def listar_asignaturas(self) -> list[Asignatura]:
        return self._asignaturas.listar()

    # Calificaciones
    def registrar_calificacion(self, cedula: str, codigo: str, nota: float) -> None:
        estudiante = self.buscar_estudiante(cedula)
        asignatura = self.buscar_asignatura(codigo)
        estudiante.agregar_calificacion(Calificacion(asignatura, nota))
        self._pila_deshacer.append((cedula, codigo))  # [Tema 3.1 · Pila] entra arriba
        self._notificar("Calificación registrada", f"{estudiante.nombre} - {asignatura.nombre}: {nota}")

    def deshacer_ultima_calificacion(self) -> str:
        if not self._pila_deshacer:
            raise NoEncontrado("No hay calificaciones para deshacer.")
        cedula, codigo = self._pila_deshacer.pop()  # [Tema 3.1 · Pila] sale el último
        estudiante = self.buscar_estudiante(cedula)
        estudiante.quitar_calificacion(codigo)
        detalle = f"{estudiante.nombre} - {codigo}"
        self._notificar("Calificación deshecha", detalle)
        return detalle
