# Plan de estudios — Carrera de Desarrollo y Programación de Videojuegos

> **Departamento:** Programación y Tecnología · **Responsable del plan:** Dirección Académica

## Perfil de ingreso

* **No hay requisitos obligatorios.** La carrera sirve para quien nunca programó, para quien programa en otros ámbitos (web, aplicaciones, sistemas) y quiere pasar a los juegos, y para quien viene del diseño, el arte o el sonido y quiere implementar sus propias ideas
* Al empezar se hace una [evaluación diagnóstica](evaluacion-diagnostica.md) que define la **ruta** de cada estudiante
* Si estudian varias personas juntas, cada una lleva su propio [registro de progreso](../plantillas/registro-progreso.md) y sus entregas en su carpeta (ver [cómo entregar](../ENTREGAS.md)). Las **revisiones de código entre pares** son parte de la carrera

## Principios del departamento

* **Aprender Unity no es aprender a desarrollar videojuegos.** Cada materia enseña primero el problema y el principio (por qué existe un game loop, qué es un vector, cuándo un patrón ayuda) y después cómo se resuelve en el motor
* **No se entregan sistemas completos para copiar.** Las clases y las resoluciones dividen cada problema en pasos, explican qué implementar y por qué, usan pseudocódigo y fragmentos de código, y dejan que cada estudiante lo resuelva. La implementación completa aparece solo cuando hace falta para demostrar un concepto
* **Contra la sobreingeniería.** Un patrón se usa cuando resuelve un problema que ya existe, no "por las dudas". Cada patrón se enseña con su "cuándo sí" y su "cuándo no"
* **Un juego no es una aplicación.** Quien viene del desarrollo de software tiene una ventaja enorme, pero también hábitos que en los juegos no sirven. La carrera marca esas diferencias explícitamente
* **Se considera la versión de las herramientas.** Los ejemplos usan Unity 6, Godot 4 y Unreal Engine 5. Las APIs cambian: ante una diferencia, manda la documentación oficial de la versión instalada

## Rutas según la experiencia previa

| Si venís de... | Qué te va a servir | Riesgo a cuidar | Ruta |
|---|---|---|---|
| **Sin experiencia en programación** | Ninguna mala costumbre | Copiar código sin entenderlo; frustrarse con los primeros errores | Nivel 1 completo a ritmo normal, con ejercicios extra de PR01 |
| **Programación en otros ámbitos** (web, aplicaciones, sistemas) | Lógica, POO, Git, depuración, arquitectura | Tratar el juego como una aplicación; sobrediseñar; subestimar la matemática y el tiempo real | **Examen de suficiencia** de PR01–PR04 (parte C de la diagnóstica); foco en PR05, PR06 y "un juego no es una aplicación" |
| **Diseño de juegos** | Saber qué tiene que sentir el jugador | Querer implementar todo antes de dominar lo básico | Nivel 1 completo; aprovechar en PR08 y PR10 |
| **Arte o sonido** | Pensamiento visual o rítmico | Abandonar ante la abstracción | Nivel 1 completo; aprovechar en PR13 (shaders) y en la integración de assets |

* **Suficiencia:** quien aprueba la parte C de la diagnóstica con 7 o más puede saltear las clases de PR01–PR04, pero **debe** entregar su proyecto de nivel 1

## Competencias del egresado

1. **Programar** con fluidez en C# y leer C++ y GDScript
2. **Aplicar matemática** de juegos: vectores, trigonometría, matrices, interpolación, rotaciones
3. **Elegir estructuras de datos y algoritmos** adecuados al tiempo real
4. **Programar gameplay** en Unity: movimiento, cámara, input, física, game feel
5. **Diseñar la arquitectura** de un juego con componentes, eventos y datos, usando patrones solo cuando aportan valor
6. **Implementar sistemas**: interacción, inventario, combate, IA, guardado, UI
7. **Escribir shaders** básicos y entender el pipeline gráfico
8. **Crear herramientas** de editor para el equipo
9. **Medir y optimizar** el rendimiento con el profiler
10. **Depurar y testear** de forma sistemática
11. **Entender el multijugador**: autoridad, latencia, sincronización
12. **Trabajar con otros motores** (Godot, Unreal) y entender cómo funciona un motor por dentro
13. **Publicar**: builds, plataformas, versionado
14. **Colaborar**: Git, revisiones de código, documentación técnica, trabajo con diseño, arte y sonido

## Estructura en niveles

Se avanza de nivel por **competencias demostradas** (proyecto de nivel aprobado), no solo por tiempo cursado.

| Nivel | Materias | Proyecto de nivel |
|---|---|---|
| **1 — Fundamentos** | PR00 a PR05 | **Juego de consola en C#** (sin motor): por ejemplo, un roguelike en texto o un juego de cartas, con estructuras de datos elegidas y justificadas, versionado en Git |
| **2 — Programación de gameplay** | PR06 a PR12 | **Juego completo de una pantalla en Unity**: movimiento con game feel, enemigos con IA, un sistema (inventario o combate), guardado y menús |
| **3 — Técnicas avanzadas** | PR13 a PR19 | **Proyecto técnico**: un sistema avanzado a elección (multijugador, herramienta de editor, shader complejo, IA avanzada) con informe de profiling y tests |
| **4 — Profesionalización** | PR20 a PR22 | **Vertical slice en equipo** (idealmente con estudiantes de Game Design, Pixel Art o Game Audio), con revisión de código del comité |

## Materias, profesores y correlatividades

| Código | Materia | Profesor responsable | Clases | Correlativas |
|---|---|---|---|---|
| PR00 | [Evaluación diagnóstica](evaluacion-diagnostica.md) | Dirección Académica | 1 | — |
| PR01 | [Fundamentos de programación con C#](pr01-fundamentos-programacion.md) | Profesor de Programación de Videojuegos | 6 | PR00 |
| PR02 | [Programación orientada a objetos y C# intermedio](pr02-poo-csharp.md) | Profesor de Programación de Videojuegos | 4 | PR01 |
| PR03 | [Algoritmos y estructuras de datos para juegos](pr03-algoritmos.md) | Profesor de Arquitectura de Software | 3 | PR02 |
| PR04 | [Control de versiones y flujo de trabajo](pr04-git.md) | Profesor de Programación de Videojuegos | 2 | PR01 |
| PR05 | [Matemática para videojuegos](pr05-matematica.md) | Profesor de Matemática y Física | 5 | PR01 |
| PR06 | [Unity: fundamentos del motor](pr06-unity-fundamentos.md) | Profesor especializado en Unity | 4 | PR02, PR04 |
| PR07 | [Física y colisiones](pr07-fisica.md) | Profesor de Matemática y Física | 3 | PR05, PR06 |
| PR08 | [Programación de gameplay: movimiento, cámara e input](pr08-gameplay.md) | Profesor de Programación de Videojuegos | 4 | PR07 |
| PR09 | [Arquitectura y patrones](pr09-arquitectura.md) | Profesor de Arquitectura de Software | 5 | PR03, PR06 |
| PR10 | [Sistemas de gameplay](pr10-sistemas.md) | Profesor de Programación de Videojuegos | 4 | PR08, PR09 |
| PR11 | [Inteligencia artificial](pr11-ia.md) | Profesor de Inteligencia Artificial | 4 | PR05, PR09 |
| PR12 | [Persistencia de datos y guardado](pr12-persistencia.md) | Profesor de Programación de Videojuegos | 2 | PR09 |
| PR13 | [Programación gráfica y shaders](pr13-graficos-shaders.md) | Profesor de Programación Gráfica | 4 | PR05, PR06 |
| PR14 | [Herramientas y extensión del editor](pr14-herramientas.md) | Profesor de Arquitectura de Software | 2 | PR09 |
| PR15 | [Optimización y profiling](pr15-optimizacion.md) | Profesor de Optimización y Rendimiento | 3 | PR03, PR09 |
| PR16 | [Testing y debugging](pr16-testing-debugging.md) | Profesor de Programación de Videojuegos | 2 | PR09 |
| PR17 | [Networking y multiplayer](pr17-networking.md) | Profesor de Programación de Videojuegos | 4 | PR10 |
| PR18 | [Otros motores: Godot y Unreal](pr18-otros-motores.md) | Profesores especializados en Godot y en Unreal Engine | 3 | PR09 |
| PR19 | [Cómo funciona un motor por dentro](pr19-motores-por-dentro.md) | Profesor de Programación Gráfica (con Optimización y Rendimiento) | 2 | PR13, PR15 |
| PR20 | [Builds, plataformas y publicación técnica](pr20-builds-publicacion.md) | Profesor de Programación de Videojuegos (con Producción y Gestión) | 2 | PR15, PR16 |
| PR21 | [La profesión del programador de videojuegos](pr21-profesion.md) | Profesor de Desarrollo Profesional | 1 | PR20 |
| PR22 | [Proyecto integrador](pr22-proyecto-integrador.md) | Comité de profesores | 6 | Nivel 3 completo |
| — | 2 seminarios | Invitados | 2 | — |

**Total:** 76 clases de 3 horas + 2 seminarios → con 2 clases por semana, **≈ 9 meses y medio**. Ver el [cronograma](cronograma.md).

## Mapa de correlatividades

```
PR00 ─► PR01 ─┬─► PR02 ─► PR03 ─────────────┐
              ├─► PR04                      │
              └─► PR05 ───────────────┐     │
PR02 + PR04 ─► PR06                   │     │
PR05 + PR06 ─► PR07 ─► PR08           │     │
PR03 + PR06 ─► PR09 ─┬─► PR12, PR14, PR16, PR18
                     ├─► PR11 (+ PR05)
                     └─► PR15 (+ PR03)
PR08 + PR09 ─► PR10 ─► PR17
PR05 + PR06 ─► PR13
PR13 + PR15 ─► PR19
PR15 + PR16 ─► PR20 ─► PR21
Nivel 3 completo ─► PR22 (proyecto integrador)
```

## Relación con otras carreras de la academia

| Esta materia | Se complementa con |
|---|---|
| PR08 Gameplay | Game Design GD06 (game feel) |
| PR10 Sistemas | Game Design GD09–GD12 (sistemas, balance, combate) |
| PR11 IA | Game Design GD12 (enemigos y encuentros) |
| PR13 Shaders | Pixel Art PA13 (shaders para pixel art) |
| PR16 Testing | Game Design GD16 (playtesting y telemetría) |
| PR10 / PR08 | Game Audio (implementación de audio, eventos) |

* Carreras de la academia: [Game Design](https://github.com/matias1543/Game_Design_Institute_Claude_2026) · [Pixel Art](https://github.com/matias1543/Pixel_Art_Game_Institute_Claude_2026) · [Game Audio](https://github.com/matias1543/Game_Audio_Institute_Claude_2026)

## Modalidad

* Cada materia indica departamento, profesor responsable, correlativas, objetivos y conocimientos previos, y termina con errores frecuentes, actividades, criterios de evaluación, bibliografía y autoevaluación
* **Modo Taller** en las clases prácticas: el profesor guía paso a paso, sin resolver todo el ejercicio
* **Modo Code Review** en las entregas: se revisa legibilidad, arquitectura, rendimiento, mantenibilidad y **adecuación al contexto** (un prototipo y un sistema de producción no se revisan igual)
* **Evaluación formativa** de 1 a 10 con [rúbricas](evaluacion.md)
* **Seguimiento**: [registro de progreso](../plantillas/registro-progreso.md) al final de cada materia
