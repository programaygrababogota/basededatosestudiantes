#!/usr/bin/env python3
"""
Sistema de Gestión de Estudiantes y Calificaciones.

Punto de entrada de la aplicación.
Ejecutar con: python main.py
"""

# ── Importaciones ─────────────────────────────────────────────
from gestor import GestorAcademico
from menu import Menu


# ── Función principal ─────────────────────────────────────────
def main() -> None:
    """Construye los objetos de la aplicación y arranca el menú."""
    gestor = GestorAcademico()   # Guarda y administra los datos
    menu = Menu(gestor)          # El menú recibe el gestor desde afuera
    menu.iniciar()


# ── Punto de arranque ─────────────────────────────────────────
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nPrograma finalizado por el usuario.")