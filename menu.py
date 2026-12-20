"""
Menú de consola del sistema.

Esta capa solo se encarga de la interacción con el usuario:
mostrar opciones, pedir datos e imprimir resultados.
No contiene reglas de negocio ni guarda datos.
"""


class Menu:
    """Menú principal de la aplicación por consola."""

    # ── Construcción ──────────────────────────────────────────
    def __init__(self) -> None:
        # Más adelante aquí recibirás los servicios, por ejemplo:
        # def __init__(self, servicio_estudiantes, servicio_asignaturas): ...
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
            except Exception as error:
                # Más adelante: captura primero tus excepciones propias
                # (duplicados, rango inválido, no encontrado) con mensajes claros.
                print(f"\n[Error] {error}")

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

    # ── Acciones del menú ─────────────────────────────────────
    # Cada una seguirá el mismo patrón:
    #   1) pedir datos con input()
    #   2) llamar al servicio correspondiente
    #   3) mostrar el resultado con print()

    def _registrar_estudiante(self) -> None:
        self._titulo("Registrar estudiante")
        #print("(pendiente de implementar)")
        print("Es momento de agregar un estudiante nuevo al sistema: ")
        cedula=int(input("1. Ingrese el número de cédula del estudiante: "))
        nombre=input("2. Ingrese el nombre completo del estudiante: ")
        correoPersonal=input("3. Ingrese el correo electrónico personal del estudiante: ")

    def _consultar_estudiantes(self) -> None:
        self._titulo("Consultar estudiantes")
        print("(pendiente de implementar)")

    def _registrar_asignatura(self) -> None:
        self._titulo("Registrar asignatura")
        print("(pendiente de implementar)")

    def _consultar_asignaturas(self) -> None:
        self._titulo("Consultar asignaturas")
        print("(pendiente de implementar)")

    def _registrar_calificacion(self) -> None:
        self._titulo("Registrar calificación")
        print("(pendiente de implementar)")

    def _consultar_calificaciones(self) -> None:
        self._titulo("Consultar calificaciones de un estudiante")
        print("(pendiente de implementar)")

    def _ver_promedio_y_estado(self) -> None:
        self._titulo("Promedio y estado académico")
        print("(pendiente de implementar)")

    def _salir(self) -> None:
        print("\nGracias por usar el sistema. ¡Hasta pronto!")
        self._ejecutando = False