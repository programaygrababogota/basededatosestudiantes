"""
Sistema de Gestión de Estudiantes y Calificaciones.

Punto de entrada de la aplicación.
Ejecutar con: python main.py
"""

# Importaciones
from comportamiento import EstadisticasEventos, HistorialEventos
from configuracion import Configuracion
from gestor import GestorAcademico
from menu import Menu
from modelos import Asignatura, Estudiante
from repositorio import RepositorioMemoria


# Función principal
def main() -> None:
    """Crea los objetos, los conecta entre sí y arranca el menú."""
    config = Configuracion()  # [Tema 4.2 · Singleton]

    # [Tema 2.2 · Dependencia inversa] Aquí se eligen las implementaciones concretas
    # [Tema 3.3 · Colecciones genéricas] El mismo repositorio, con dos tipos distintos
    gestor = GestorAcademico(
        RepositorioMemoria[Estudiante](),
        RepositorioMemoria[Asignatura](),
    )

    # [Tema 4.4 · Observer] Se suscriben dos observadores al gestor
    historial = HistorialEventos(config.tamano_historial)
    estadisticas = EstadisticasEventos()
    gestor.suscribir(historial)
    gestor.suscribir(estadisticas)

    Menu(gestor, historial, estadisticas).iniciar()


# Punto de arranque
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nPrograma finalizado por el usuario.")
