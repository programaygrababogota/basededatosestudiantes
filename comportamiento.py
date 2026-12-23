"""
[Tema 4.4 · Patrones de comportamiento: Strategy y Observer] Definen cómo se comunican los objetos
y cómo se reparten las responsabilidades.

- Strategy: varias formas de calcular el promedio, intercambiables.
- Observer: el gestor avisa de cada cambio a quien esté suscrito.
"""

from __future__ import annotations

from collections import Counter, deque
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from modelos import Calificacion


# ── [Tema 4.4 · Strategy] ─────────────────────────────────────
# [Tema 2.3 · Interfaz funcional] Cada estrategia es una función con la firma
# EstrategiaPromedio (ver interfaces.py).

def promedio_simple(calificaciones: list[Calificacion]) -> float:
    """[Tema 4.4 · Strategy] Estrategia 1: todas las notas pesan igual."""
    if not calificaciones:
        return 0.0
    return sum(c.nota for c in calificaciones) / len(calificaciones)


def promedio_ponderado(calificaciones: list[Calificacion]) -> float:
    """[Tema 4.4 · Strategy] Estrategia 2: las asignaturas con más créditos pesan más."""
    creditos = sum(c.asignatura.creditos for c in calificaciones)
    if creditos == 0:
        return 0.0
    return sum(c.nota * c.asignatura.creditos for c in calificaciones) / creditos


ESTRATEGIAS_PROMEDIO = {
    "Simple": promedio_simple,
    "Ponderado por créditos": promedio_ponderado,
}


# ── [Tema 4.4 · Observer] ─────────────────────────────────────
class HistorialEventos:
    """
    [Tema 4.4 · Observer] Observador concreto que guarda los últimos eventos.

    [Tema 3.1 · Cola] deque con tamaño máximo: los eventos entran por un
    extremo y, al llenarse, sale el más antiguo (FIFO).
    [Tema 3.4 · Tradicional vs moderna: list vs deque] Con una lista, quitar el primero
    (list.pop(0)) es O(n); deque lo hace en O(1).
    """

    def __init__(self, tamano: int) -> None:
        self._eventos: deque[str] = deque(maxlen=tamano)

    def actualizar(self, evento: str, detalle: str) -> None:
        self._eventos.append(f"{evento}: {detalle}")

    def eventos(self) -> list[str]:
        return list(self._eventos)


class EstadisticasEventos:
    """
    [Tema 4.4 · Observer] Observador concreto que cuenta cuántas veces ocurre cada tipo de evento.

    [Tema 3.4 · Tradicional vs moderna: dict vs Counter] Counter es un dict especializado en contar:
    evita escribir a mano "si no existe la clave, empezar en 0".
    """

    def __init__(self) -> None:
        self._conteo: Counter[str] = Counter()

    def actualizar(self, evento: str, detalle: str) -> None:
        self._conteo[evento] += 1

    def resumen(self) -> dict[str, int]:
        return dict(self._conteo)
