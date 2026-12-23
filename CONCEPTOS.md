# Mapa de conceptos aplicados

Cada concepto está marcado en el código con una etiqueta `[Tema X.Y]`. Para encontrarlas todas:

```bash
grep -n "Tema" *.py
```

Cada etiqueta nombra el concepto puntual, por ejemplo `[Tema 4.4 · Observer]`, `[Tema 4.2 · Builder]` o `[Tema 3.1 · Pila]`. Para ver solo uno:

```bash
grep -n "Observer" *.py
```

## 1. Principios avanzados de POO

| Subtema | Dónde | Cómo se aplica |
|---|---|---|
| 1.1 Cohesión | `modelos.py` · `Estudiante.agregar_calificacion` | El estudiante valida sus propias calificaciones; cada clase hace una sola cosa |
| 1.1 Acoplamiento | `creacionales.py` · `FabricaEstudiantes` | El menú ya no conoce las subclases de `Estudiante` |
| 1.1 Reutilización | `repositorio.py`, `gestor.py` (`_registrar`, `_buscar`), `estructurales.py` (`con_titulo`) | Una clase o función escrita una vez y usada en varios lugares |
| 1.2 Excepciones en POO | `excepciones.py`, `menu.py` · `iniciar`, `_leer_numero` | Jerarquía de excepciones con herencia; un solo `except` atrapa todas las hijas |

## 2. Interfaces y clases abstractas

| Subtema | Dónde | Cómo se aplica |
|---|---|---|
| 2.1 Interfaces vs clases abstractas | `interfaces.py` (`Protocol`) y `modelos.py` · `Estudiante` (`ABC`) | Ver la tabla comparativa más abajo |
| 2.2 Diseño orientado a interfaces y dependencia inversa | `gestor.py` · `GestorAcademico.__init__`, `main.py` | El gestor depende de la interfaz `Repositorio`; `main.py` le inyecta la implementación concreta |
| 2.3 Interfaces funcionales | `interfaces.py` · `EstrategiaPromedio`, `comportamiento.py` | Contrato de una sola operación que cumplen funciones simples |
| 2.4 Uso en frameworks modernos | `repositorio.py` · `__len__`, `__iter__`; `estructurales.py` · `con_titulo` | Protocolos de `collections.abc` (como en Django) y decoradores (como `@app.route` en Flask) |

| | Clase abstracta (`ABC`) | Interfaz (`Protocol`) |
|---|---|---|
| ¿Tiene código? | Sí, puede compartir métodos implementados | No, solo firmas |
| ¿Cómo se cumple? | Heredando explícitamente | Con tener los métodos, sin heredar |
| ¿Se puede instanciar? | No (lanza `TypeError`) | No se instancia; solo describe un contrato |
| Ejemplo en el proyecto | `Estudiante`, `ElementoReporte` | `Repositorio`, `Observador` |

## 3. Estructuras de datos avanzadas

| Subtema | Dónde | Cómo se aplica |
|---|---|---|
| 3.1 Lista | `modelos.py` · `Estudiante.calificaciones` | Calificaciones en orden de registro |
| 3.1 Pila | `gestor.py` · `_pila_deshacer` | Opción 8: deshacer la última calificación (LIFO) |
| 3.1 Cola | `comportamiento.py` · `HistorialEventos` (`deque`) | Opción 9: últimos eventos (FIFO, tamaño máximo) |
| 3.1 Conjunto | `modelos.py` · `Estudiante._codigos_calificados` | Evita notas duplicadas en la misma asignatura |
| 3.2 Mapas (Map/HashMap) | `repositorio.py` (`dict`), `menu.py` · `_opciones` | Búsqueda directa por cédula o código |
| 3.3 Colecciones genéricas | `repositorio.py` · `RepositorioMemoria[T]`, `interfaces.py` · `Repositorio[T]` | La misma clase guarda estudiantes o asignaturas |
| 3.4 Tradicional vs moderna | `repositorio.py`, `comportamiento.py` | Ver la tabla comparativa más abajo |

| Necesidad | Estructura tradicional | Colección moderna usada | Ventaja |
|---|---|---|---|
| Buscar por clave | Recorrer una lista: O(n) | `dict`: O(1) | Acceso directo |
| Cola con límite | `list` + `pop(0)`: O(n) | `deque(maxlen=...)`: O(1) | Descarta el más antiguo solo |
| Contar eventos | `dict` + `if clave not in ...` | `Counter` | Menos código |
| Evitar duplicados | Revisar la lista completa | `set`: O(1) | Verificación instantánea |

## 4. Patrones de diseño

| Subtema | Dónde | Cómo se aplica |
|---|---|---|
| 4.1 Propósito y clasificación | `creacionales.py` (docstring inicial) | Creacionales, estructurales y de comportamiento: un archivo por categoría |
| 4.2 Singleton | `configuracion.py` · `Configuracion` | Una sola instancia con la escala de notas y la estrategia de promedio |
| 4.2 Factory | `creacionales.py` · `FabricaEstudiantes` | Crea `EstudianteRegular` o `EstudianteBecado` según la opción |
| 4.2 Builder | `creacionales.py` · `ReporteEstudianteBuilder` | Arma los reportes de las opciones 6 y 7 paso a paso |
| 4.3 Adapter | `estructurales.py` · `AdaptadorEscala5` | Opción 5: permite ingresar notas de 0 a 100 |
| 4.3 Composite | `estructurales.py` · `SeccionReporte`, `LineaReporte` | Los reportes son árboles de secciones y líneas |
| 4.3 Decorator | `estructurales.py` · `con_titulo` | Agrega el título a cada acción del menú |
| 4.4 Observer | `gestor.py` (sujeto), `comportamiento.py` (observadores) | Historial y contador reaccionan a cada registro |
| 4.4 Strategy | `comportamiento.py` · `promedio_simple`, `promedio_ponderado` | Opción 7 muestra los dos promedios; el estado usa el configurado |
