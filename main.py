#!/usr/bin/env python3
"""
Sistema de Gestión de Estudiantes y Calificaciones.

Punto de entrada de la aplicación.
Ejecutar con: python main.py
"""

# ── Importaciones ─────────────────────────────────────────────
from menu import Menu


# ── Función principal ─────────────────────────────────────────
def main() -> None:
    """Construye los objetos de la aplicación y arranca el menú."""
    # 1. Crear los repositorios (dónde se guardan los datos)
    # 2. Crear los servicios, pasándoles los repositorios
    # 3. Crear el menú, pasándole los servicios
    menu = Menu()
    menu.iniciar()


# ── Punto de arranque ─────────────────────────────────────────
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nPrograma finalizado por el usuario.")