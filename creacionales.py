"""
[Tema 4.1 · Patrones de diseño: propósito y clasificación]
Un patrón de diseño es una solución probada a un problema que se repite.
Según el libro de la "Banda de los Cuatro" (Gamma et al., 1994) se clasifican en:
- Creacionales: cómo se crean los objetos (este archivo y configuracion.py).
- Estructurales: cómo se combinan los objetos (estructurales.py).
- De comportamiento: cómo se comunican los objetos (comportamiento.py).

[Tema 4.2 · Patrones creacionales: Factory y Builder] (Singleton está en configuracion.py).
"""

from __future__ import annotations

from comportamiento import ESTRATEGIAS_PROMEDIO
from estructurales import LineaReporte, SeccionReporte
from excepciones import DatoInvalido
from modelos import Estudiante, EstudianteBecado, EstudianteRegular


class FabricaEstudiantes:
    """
    [Tema 4.2 · Factory] Crea el tipo de estudiante correcto a partir de una opción.

    [Tema 1.1 · Acoplamiento] El menú ya no conoce las subclases de
    Estudiante; si se agrega un tipo nuevo, solo cambia esta clase.
    """

    _tipos = {"1": EstudianteRegular, "2": EstudianteBecado}

    @classmethod
    def crear(cls, tipo: str, cedula: str, nombre: str, correo: str) -> Estudiante:
        clase = cls._tipos.get(tipo)
        if clase is None:
            raise DatoInvalido(f"El tipo de estudiante '{tipo}' no existe.")
        return clase(cedula, nombre, correo)


class ReporteEstudianteBuilder:
    """
    [Tema 4.2 · Builder] Arma el reporte de un estudiante paso a paso; cada método agrega
    una parte y devuelve self para poder encadenar las llamadas.
    El resultado es un árbol [Tema 4.3 · Composite] (ver estructurales.py).
    """

    def __init__(self, estudiante: Estudiante) -> None:
        self._estudiante = estudiante
        self._reporte = SeccionReporte(str(estudiante))

    def con_calificaciones(self) -> ReporteEstudianteBuilder:
        seccion = SeccionReporte("Calificaciones:")
        for calificacion in self._estudiante.calificaciones:
            seccion.agregar(LineaReporte(str(calificacion)))
        if not self._estudiante.calificaciones:
            seccion.agregar(LineaReporte("Sin calificaciones registradas."))
        self._reporte.agregar(seccion)
        return self

    def con_promedios(self) -> ReporteEstudianteBuilder:
        seccion = SeccionReporte("Promedios:")
        for nombre, estrategia in ESTRATEGIAS_PROMEDIO.items():
            seccion.agregar(LineaReporte(f"{nombre}: {self._estudiante.promedio(estrategia):.2f}"))
        self._reporte.agregar(seccion)
        return self

    def con_estado(self) -> ReporteEstudianteBuilder:
        e = self._estudiante
        self._reporte.agregar(
            LineaReporte(f"Estado: {e.estado()} (mínimo {e.tipo().lower()}: {e.nota_minima()})")
        )
        return self

    def construir(self) -> SeccionReporte:
        return self._reporte
