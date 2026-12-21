"""
Menú de consola del sistema.

Esta capa solo se encarga de la interacción con el usuario:
mostrar opciones, pedir datos e imprimir resultados.
No contiene reglas de negocio ni guarda datos.
"""

from excepciones import ErrorSistemaAcademico
from gestor import GestorAcademico
from modelos import Asignatura, EstudianteBecado, EstudianteRegular

# Tipos de estudiante disponibles (fábrica simple con un diccionario)
TIPOS_ESTUDIANTE = {"1": EstudianteRegular, "2": EstudianteBecado}


class Menu:
    """Menú principal de la aplicación por consola."""

    def __init__(self, gestor: GestorAcademico) -> None:
        self._gestor = gestor  # Se recibe desde main.py (inversión de dependencias)
        self._ejecutando = False

        # Diccionario: tecla -> (texto que se muestra, método que se ejecuta)
        self._opciones = {
            "1": ("Registrar estudiante", self._registrar_estudiante),
            "2": ("Consultar estudiantes", self._consultar_estudiantes),
            "3": ("Registrar asignatura", self._registrar_asignatura),
            "4": ("Consultar asignaturas", self._consultar_asignaturas),
            "5": ("Registrar calificación", self._registrar_calificacion),
            "6": ("Consultar calificaciones de un estudiante", self._consultar_calificaciones),
            "7": ("Ver promedio y estado académico", self._ver_promedio_y_estado),
            "0": ("Salir", self._salir),
        }

    # ── Ciclo principal ───────────────────────────────────────
    def iniciar(self) -> None:
        """Muestra el menú una y otra vez hasta que el usuario elija salir."""
        self._ejecutando = True

        while self._ejecutando:
            self._mostrar_opciones()
            opcion = input("\nSeleccione una opción: ").strip()

            accion = self._opciones.get(opcion)
            if accion is None:
                print("\nOpción no válida. Intente de nuevo.")
                self._pausar()
                continue

            _, metodo = accion
            try:
                metodo()
            except ErrorSistemaAcademico as error:
                print(f"\n[Error] {error}")
            except ValueError:
                print("\n[Error] Debe ingresar un número válido.")

            if self._ejecutando:
                self._pausar()

    # ── Utilidades de pantalla ────────────────────────────────
    def _mostrar_opciones(self) -> None:
        self._titulo("SISTEMA DE GESTIÓN DE ESTUDIANTES Y CALIFICACIONES")
        for tecla, (texto, _) in self._opciones.items():
            print(f"  {tecla}. {texto}")

    @staticmethod
    def _titulo(texto: str) -> None:
        print("\n" + "=" * 60)
        print(texto.center(60))
        print("=" * 60)

    @staticmethod
    def _pausar() -> None:
        input("\nPresione Enter para continuar...")

    # ── Acciones del menú: pedir datos → llamar al gestor → mostrar ──
    def _registrar_estudiante(self) -> None:
        self._titulo("Registrar estudiante")
        cedula = input("1. Cédula: ").strip()
        nombre = input("2. Nombre completo: ").strip().title()
        correo_personal = input("3. Correo personal: ").strip()
        tipo = input("4. Tipo (1 = Regular, 2 = Becado): ").strip()

        clase = TIPOS_ESTUDIANTE.get(tipo)
        if clase is None:
            print("\nTipo no válido.")
            return
        self._gestor.registrar_estudiante(clase(cedula, nombre, correo_personal))
        print(f"\nEstudiante {nombre} registrado.")

    def _consultar_estudiantes(self) -> None:
        self._titulo("Consultar estudiantes")
        estudiantes = self._gestor.listar_estudiantes()
        if not estudiantes:
            print("No hay estudiantes registrados.")
        for estudiante in estudiantes:
            print(estudiante)

    def _registrar_asignatura(self) -> None:
        self._titulo("Registrar asignatura")
        codigo = input("1. Código: ").strip().upper()
        nombre = input("2. Nombre: ").strip()
        creditos = int(input("3. Créditos: "))
        self._gestor.registrar_asignatura(Asignatura(codigo, nombre, creditos))
        print(f"\nAsignatura {nombre} registrada.")

    def _consultar_asignaturas(self) -> None:
        self._titulo("Consultar asignaturas")
        asignaturas = self._gestor.listar_asignaturas()
        if not asignaturas:
            print("No hay asignaturas registradas.")
        for asignatura in asignaturas:
            print(asignatura)

    def _registrar_calificacion(self) -> None:
        self._titulo("Registrar calificación")
        cedula = input("1. Cédula del estudiante: ").strip()
        codigo = input("2. Código de la asignatura: ").strip().upper()
        nota = float(input("3. Nota (0.0 - 5.0): "))
        self._gestor.registrar_calificacion(cedula, codigo, nota)
        print("\nCalificación registrada.")

    def _consultar_calificaciones(self) -> None:
        self._titulo("Consultar calificaciones de un estudiante")
        estudiante = self._gestor.buscar_estudiante(input("Cédula: ").strip())
        print(f"\n{estudiante}")
        if not estudiante.calificaciones:
            print("Sin calificaciones registradas.")
        for calificacion in estudiante.calificaciones:
            print(f"  - {calificacion}")

    def _ver_promedio_y_estado(self) -> None:
        self._titulo("Promedio y estado académico")
        estudiante = self._gestor.buscar_estudiante(input("Cédula: ").strip())
        print(f"\n{estudiante}")
        print(f"Promedio: {estudiante.promedio():.2f}")
        print(f"Nota mínima para aprobar ({estudiante.tipo()}): {estudiante.nota_minima()}")
        print(f"Estado: {estudiante.estado()}")

    def _salir(self) -> None:
        print("\nGracias por usar el sistema. ¡Hasta pronto!")
        self._ejecutando = False
