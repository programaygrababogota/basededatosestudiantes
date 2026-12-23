# Sistema de Gestión de Estudiantes y Calificaciones

Aplicación de consola en Python que aplica Programación Orientada a Objetos.

## Ejecutar

```bash
python main.py
```

Requiere Python 3.10 o superior. No usa librerías externas.

## Archivos

| Archivo | Responsabilidad |
|---|---|
| `main.py` | Crea los objetos, los conecta y arranca el menú |
| `menu.py` | Interacción con el usuario (consola) |
| `gestor.py` | Administra estudiantes, asignaturas y calificaciones |
| `modelos.py` | Clases del dominio |
| `repositorio.py` | Almacenamiento genérico en memoria (`dict`) |
| `interfaces.py` | Contratos: `Repositorio`, `Observador`, `EstrategiaPromedio` |
| `configuracion.py` | Configuración global (Singleton) |
| `creacionales.py` | Patrones Factory y Builder |
| `estructurales.py` | Patrones Adapter, Composite y Decorator |
| `comportamiento.py` | Patrones Strategy y Observer |
| `excepciones.py` | Errores propios del sistema |

El detalle de dónde se aplica cada tema del curso está en [CONCEPTOS.md](CONCEPTOS.md).

## Conceptos aplicados

- **Clases:** `Asignatura`, `Calificacion`, `Estudiante`, `EstudianteRegular`, `EstudianteBecado`, `GestorAcademico`, `Menu`.
- **Abstracción:** `Estudiante` es abstracta (`abc.ABC`) con los métodos abstractos `nota_minima()` y `tipo()`.
- **Herencia y polimorfismo:** `EstudianteRegular` y `EstudianteBecado` heredan de `Estudiante`. El método `estado()` es el mismo para ambos, pero el resultado cambia según la nota mínima de cada tipo (3.0 regular, 3.5 becado).
- **SOLID:**
  - *Responsabilidad única (S):* cada clase hace una sola cosa (menú, datos, modelos).
  - *Abierto/cerrado (O):* se puede agregar un nuevo tipo de estudiante sin modificar `estado()` ni `promedio()`.
  - *Inversión de dependencias (D):* `Menu` recibe el gestor desde `main.py` en lugar de crearlo.
- **Estructuras de datos:** diccionarios (mapas), listas, pila (deshacer), cola (historial) y conjunto (evitar notas duplicadas).
- **Excepciones:** `RegistroDuplicado`, `NotaFueraDeRango`, `NoEncontrado` y `DatoInvalido`, todas heredan de `ErrorSistemaAcademico`.
- **Patrones:** Singleton, Factory, Builder, Adapter, Composite, Decorator, Observer, Strategy y Template Method (`estado()` usa `nota_minima()` de cada subclase).

## Criterio de aprobación

Escala de 0.0 a 5.0 (también se aceptan notas de 0 a 100, que se convierten). El estado se calcula con el promedio ponderado por créditos: un estudiante regular aprueba con ≥ 3.0 y un becado con ≥ 3.5.
