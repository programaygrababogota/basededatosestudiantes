"""
[Tema 4.3 · Patrones estructurales: Adapter, Composite y Decorator] Definen cómo se combinan clases y objetos
para formar estructuras más grandes.

- Adapter: convierte una nota en porcentaje (0-100) a la escala del sistema (0-5).
- Composite: los reportes son árboles de secciones y líneas, tratados igual.
- Decorator: agrega el título a las acciones del menú sin modificarlas.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from functools import wraps


# ── [Tema 4.3 · Adapter] ──────────────────────────────────────
class NotaEscala100:
    """[Tema 4.3 · Adapter] Clase adaptada: formato "externo": nota en porcentaje, incompatible con el sistema."""

    def __init__(self, porcentaje: float) -> None:
        self.porcentaje = porcentaje


class AdaptadorEscala5:
    """[Tema 4.3 · Adapter] Adaptador: envuelve una NotaEscala100 y la entrega en la escala que el sistema entiende."""

    def __init__(self, nota: NotaEscala100) -> None:
        self._nota = nota

    def valor(self) -> float:
        return round(self._nota.porcentaje * 5 / 100, 2)


# ── [Tema 4.3 · Composite] ────────────────────────────────────
class ElementoReporte(ABC):
    """[Tema 4.3 · Composite] Componente: hojas y secciones comparten la misma operación mostrar()."""

    @abstractmethod
    def mostrar(self, nivel: int = 0) -> str: ...


class LineaReporte(ElementoReporte):
    """[Tema 4.3 · Composite] Hoja: una línea de texto."""

    def __init__(self, texto: str) -> None:
        self._texto = texto

    def mostrar(self, nivel: int = 0) -> str:
        return "  " * nivel + self._texto


class SeccionReporte(ElementoReporte):
    """[Tema 4.3 · Composite] Compuesto: contiene líneas u otras secciones."""

    def __init__(self, titulo: str) -> None:
        self._titulo = titulo
        self._hijos: list[ElementoReporte] = []

    def agregar(self, elemento: ElementoReporte) -> None:
        self._hijos.append(elemento)

    def mostrar(self, nivel: int = 0) -> str:
        lineas = ["  " * nivel + self._titulo]
        lineas += [hijo.mostrar(nivel + 1) for hijo in self._hijos]
        return "\n".join(lineas)


# ── [Tema 4.3 · Decorator] ────────────────────────────────────
def con_titulo(texto: str):
    """
    [Tema 4.3 · Decorator] Envuelve un método e imprime un título antes de ejecutarlo.

    [Tema 1.1 · Reutilización] Antes cada acción del menú repetía su título.
    [Tema 2.4 · Frameworks: decoradores] Es el mismo mecanismo de @app.route en Flask
    o @app.get en FastAPI.
    """

    def decorador(metodo):
        @wraps(metodo)
        def envoltura(*args, **kwargs):
            print("\n" + "=" * 60)
            print(texto.center(60))
            print("=" * 60)
            return metodo(*args, **kwargs)

        return envoltura

    return decorador
