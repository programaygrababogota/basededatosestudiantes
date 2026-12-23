"""
Interfaces del sistema.

[Tema 2.1 · Interfaz vs clase abstracta]
- Clase abstracta (abc.ABC): puede tener código compartido y obliga a las hijas
  a implementar ciertos métodos. Se hereda de forma explícita.
  Ejemplo: Estudiante en modelos.py.
- Interfaz (typing.Protocol): solo define el contrato, sin código. Cualquier
  clase que tenga esos métodos la cumple, aunque no herede de ella.
  Ejemplos: Repositorio y Observador en este archivo.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Callable, Protocol, TypeVar

if TYPE_CHECKING:
    from modelos import Calificacion

T = TypeVar("T")


class Repositorio(Protocol[T]):
    """
    [Tema 2.2 · Diseño orientado a interfaces] Contrato para guardar entidades.
    [Tema 3.3 · Colección genérica] T puede ser Estudiante, Asignatura, etc.
    """

    def agregar(self, clave: str, elemento: T) -> None: ...

    def obtener(self, clave: str) -> T | None: ...

    def contiene(self, clave: str) -> bool: ...

    def listar(self) -> list[T]: ...


class Observador(Protocol):
    """[Tema 4.4 · Observer] Interfaz del observador: cualquier objeto que quiera enterarse de los eventos."""

    def actualizar(self, evento: str, detalle: str) -> None: ...


# [Tema 2.3 · Interfaz funcional] Contrato de una sola operación: cualquier
# función o lambda que reciba una lista de calificaciones y devuelva un float la cumple.
EstrategiaPromedio = Callable[[list["Calificacion"]], float]
