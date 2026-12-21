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
| `main.py` | Crea el gestor y arranca el menú |
| `menu.py` | Interacción con el usuario (consola) |
| `gestor.py` | Almacena y administra los datos (`dict` y `list`) |
| `modelos.py` | Clases del dominio |
| `excepciones.py` | Errores propios del sistema |

## Conceptos aplicados

- **Clases:** `Asignatura`, `Calificacion`, `Estudiante`, `EstudianteRegular`, `EstudianteBecado`, `GestorAcademico`, `Menu`.
- **Abstracción:** `Estudiante` es abstracta (`abc.ABC`) con los métodos abstractos `nota_minima()` y `tipo()`.
- **Herencia y polimorfismo:** `EstudianteRegular` y `EstudianteBecado` heredan de `Estudiante`. El método `estado()` es el mismo para ambos, pero el resultado cambia según la nota mínima de cada tipo (3.0 regular, 3.5 becado).
- **SOLID:**
  - *Responsabilidad única (S):* cada clase hace una sola cosa (menú, datos, modelos).
  - *Abierto/cerrado (O):* se puede agregar un nuevo tipo de estudiante sin modificar `estado()` ni `promedio()`.
  - *Inversión de dependencias (D):* `Menu` recibe el gestor desde `main.py` en lugar de crearlo.
- **Estructuras de datos:** diccionarios para estudiantes (por cédula) y asignaturas (por código); listas para las calificaciones de cada estudiante.
- **Excepciones:** `RegistroDuplicado`, `NotaFueraDeRango` y `NoEncontrado`, todas heredan de `ErrorSistemaAcademico`.
- **Patrones:** *Template Method* (`estado()` usa `nota_minima()` de cada subclase) y una fábrica simple (diccionario `TIPOS_ESTUDIANTE` en el menú).

## Criterio de aprobación

Escala de 0.0 a 5.0. Un estudiante regular aprueba con promedio ≥ 3.0 y un becado con promedio ≥ 3.5.
