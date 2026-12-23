"""
Menú de consola del sistema.

Esta capa solo se encarga de la interacción con el usuario:
mostrar opciones, pedir datos e imprimir resultados.
No contiene reglas de negocio ni guarda datos.
"""

from comportamiento import EstadisticasEventos, HistorialEventos
from creacionales import FabricaEstudiantes, ReporteEstudianteBuilder
from estructurales import AdaptadorEscala5, NotaEscala100, con_titulo
from excepciones import ErrorSistemaAcademico
from gestor import GestorAcademico
from modelos import Asignatura


class Menu:
    """Menú principal de la aplicación por consola."""

    def __init__(
        self,
        gestor: GestorAcademico,
        historial: HistorialEventos,
        estadisticas: EstadisticasEventos,
    ) -> None:
        self._gestor = gestor
        self._historial = historial
        self._estadisticas = estadisticas
        self._ejecutando = False

        # [Tema 3.2 · Mapa] Diccionario: tecla -> (texto, método)
        self._opciones = {
            "1": ("Registrar estudiante", self._registrar_estudiante),
            "2": ("Consultar estudiantes", self._consultar_estudiantes),
            "3": ("Registrar asignatura", self._registrar_asignatura),
            "4": ("Consultar asignaturas", self._consultar_asignaturas),
            "5": ("Registrar calificación", self._registrar_calificacion),
            "6": ("Consultar calificaciones de un estudiante", self._consultar_calificaciones),
            "7": ("Ver promedio y estado académico", self._ver_promedio_y_estado),
            "8": ("Deshacer última calificación", self._deshacer_calificacion),
            "9": ("Ver historial de operaciones", self._ver_historial),
            "0": ("Salir", self._salir),
        }

    # Ciclo principal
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
            # [Tema 1.2 · Manejo de excepciones] Un solo except atrapa toda la jerarquía
            try:
                metodo()
            except ErrorSistemaAcademico as error:
                print(f"\n[Error] {error}")

            if self._ejecutando:
                self._pausar()

    # Utilidades de pantalla
    def _mostrar_opciones(self) -> None:
        print("\n" + "=" * 60)
        print("SISTEMA DE GESTIÓN DE ESTUDIANTES Y CALIFICACIONES".center(60))
        print("=" * 60)
        for tecla, (texto, _) in self._opciones.items():
            print(f"  {tecla}. {texto}")

    @staticmethod
    def _pausar() -> None:
        input("\nPresione Enter para continuar...")

    @staticmethod
    def _leer_numero(mensaje: str, convertir=float):
        # [Tema 1.2 · Manejo de excepciones] Se captura ValueError y se vuelve a pedir
        while True:
            try:
                return convertir(input(mensaje).strip())
            except ValueError:
                print("  Debe ingresar un número válido.")

    @staticmethod
    def _mostrar_lista(elementos: list, mensaje_vacio: str) -> None:
        if not elementos:
            print(mensaje_vacio)
        for elemento in elementos:
            print(f"  - {elemento}")

    # Acciones del menú
    # [Tema 4.3 · Decorator] @con_titulo imprime el título de cada acción
    @con_titulo("Registrar estudiante")
    def _registrar_estudiante(self) -> None:
        cedula = input("1. Cédula: ").strip()
        nombre = input("2. Nombre completo: ").strip().title()
        correo_personal = input("3. Correo personal: ").strip()
        tipo = input("4. Tipo (1 = Regular, 2 = Becado): ").strip()
        # [Tema 4.2 · Factory] La fábrica decide qué subclase crear
        estudiante = FabricaEstudiantes.crear(tipo, cedula, nombre, correo_personal)
        self._gestor.registrar_estudiante(estudiante)
        print(f"\nEstudiante {nombre} registrado.")

    @con_titulo("Consultar estudiantes")
    def _consultar_estudiantes(self) -> None:
        self._mostrar_lista(self._gestor.listar_estudiantes(), "No hay estudiantes registrados.")

    @con_titulo("Registrar asignatura")
    def _registrar_asignatura(self) -> None:
        codigo = input("1. Código: ").strip().upper()
        nombre = input("2. Nombre: ").strip()
        creditos = self._leer_numero("3. Créditos: ", int)
        self._gestor.registrar_asignatura(Asignatura(codigo, nombre, creditos))
        print(f"\nAsignatura {nombre} registrada.")

    @con_titulo("Consultar asignaturas")
    def _consultar_asignaturas(self) -> None:
        self._mostrar_lista(self._gestor.listar_asignaturas(), "No hay asignaturas registradas.")

    @con_titulo("Registrar calificación")
    def _registrar_calificacion(self) -> None:
        cedula = input("1. Cédula del estudiante: ").strip()
        codigo = input("2. Código de la asignatura: ").strip().upper()
        escala = input("3. Escala (1 = de 0 a 5, 2 = de 0 a 100): ").strip()
        nota = self._leer_numero("4. Nota: ")
        if escala == "2":
            # [Tema 4.3 · Adapter] Convierte la nota de 0-100 a la escala del sistema
            nota = AdaptadorEscala5(NotaEscala100(nota)).valor()
            print(f"   Equivale a {nota} en escala de 0 a 5.")
        self._gestor.registrar_calificacion(cedula, codigo, nota)
        print("\nCalificación registrada.")

    @con_titulo("Consultar calificaciones de un estudiante")
    def _consultar_calificaciones(self) -> None:
        estudiante = self._gestor.buscar_estudiante(input("Cédula: ").strip())
        # [Tema 4.2 · Builder] + [Tema 4.3 · Composite]
        reporte = ReporteEstudianteBuilder(estudiante).con_calificaciones().construir()
        print("\n" + reporte.mostrar())

    @con_titulo("Promedio y estado académico")
    def _ver_promedio_y_estado(self) -> None:
        estudiante = self._gestor.buscar_estudiante(input("Cédula: ").strip())
        # [Tema 4.2 · Builder] El mismo constructor arma un reporte distinto
        reporte = ReporteEstudianteBuilder(estudiante).con_promedios().con_estado().construir()
        print("\n" + reporte.mostrar())

    @con_titulo("Deshacer última calificación")
    def _deshacer_calificacion(self) -> None:
        detalle = self._gestor.deshacer_ultima_calificacion()
        print(f"Se eliminó la calificación: {detalle}")

    @con_titulo("Historial de operaciones")
    def _ver_historial(self) -> None:
        # [Tema 4.4 · Observer] Dos observadores reaccionaron a los mismos eventos
        print("Últimos eventos (cola):")
        self._mostrar_lista(self._historial.eventos(), "  Sin eventos.")
        print("\nResumen (contador):")
        for evento, cantidad in self._estadisticas.resumen().items():
            print(f"  - {evento}: {cantidad}")

    def _salir(self) -> None:
        print("\nGracias por usar el sistema. ¡Hasta pronto!")
        self._ejecutando = False
