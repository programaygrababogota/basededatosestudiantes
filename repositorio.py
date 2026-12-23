"""
Almacenamiento en memoria.

[Tema 3.2 · Mapa (HashMap)] El dict de Python es una tabla hash: buscar,
insertar y verificar si una clave existe toma tiempo constante en promedio.

[Tema 3.4 · Tradicional vs moderna: list vs dict]
Con una lista tradicional, buscar un estudiante por cédula obliga a recorrerla
completa (O(n)). Con el dict se accede directo por la clave (O(1)).
"""

from __future__ import annotations

from typing import Generic, Iterator, TypeVar

T = TypeVar("T")


class RepositorioMemoria(Generic[T]):
    """
    [Tema 3.3 · Colección genérica] RepositorioMemoria[Estudiante] o
    RepositorioMemoria[Asignatura]: la misma clase para cualquier tipo.
    [Tema 1.1 · Reutilización] Se escribió una vez y se usa para las dos entidades.
    [Tema 2.2 · Diseño orientado a interfaces] Cumple el Protocol Repositorio sin heredar de él.
    """

    def __init__(self) -> None:
        self._datos: dict[str, T] = {}

    def agregar(self, clave: str, elemento: T) -> None:
        self._datos[clave] = elemento

    def obtener(self, clave: str) -> T | None:
        return self._datos.get(clave)

    def contiene(self, clave: str) -> bool:
        return clave in self._datos

    def listar(self) -> list[T]:
        return list(self._datos.values())

    # [Tema 2.4 · Frameworks: protocolos Sized e Iterable] Implementa los protocolos del lenguaje
    # (Sized e Iterable de collections.abc), como hacen las colecciones de
    # Django o SQLAlchemy: así funciona con len() y con for.
    def __len__(self) -> int:
        return len(self._datos)

    def __iter__(self) -> Iterator[T]:
        return iter(self._datos.values())
