"""
Configuración global del sistema.

[Tema 4.2 · Singleton] Solo puede existir UNA instancia de Configuracion.
Cada vez que se llama Configuracion() se recibe el mismo objeto, así todos
los módulos leen los mismos valores.
"""


class Configuracion:
    _instancia = None

    nota_minima: float
    nota_maxima: float
    tamano_historial: int
    estrategia_promedio: str

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia.nota_minima = 0.0
            cls._instancia.nota_maxima = 5.0
            cls._instancia.tamano_historial = 10
            # [Tema 4.4 · Strategy] Estrategia usada para decidir el estado académico
            cls._instancia.estrategia_promedio = "Ponderado por créditos"
        return cls._instancia
