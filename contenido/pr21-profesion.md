# PR21 — La profesión del programador de videojuegos

> **Departamento:** Negocios e Industria (en conjunto con Programación y Tecnología) · **Profesor responsable:** Profesor de Desarrollo Profesional · **Clases:** 1 · **Correlativas:** PR20
>
> **Objetivos de aprendizaje**
> * Conocer las especialidades de programación en la industria
> * Armar un portfolio técnico
> * Prepararse para pruebas técnicas y entrevistas
>
> **Conocimientos previos:** PR20

## Clase 1 — Roles, portfolio y entrevistas

### Especialidades
| Rol | Qué hace |
|---|---|
| **Gameplay Programmer** | Mecánicas, personajes, sistemas de juego |
| **Engine Programmer** | El motor: rendimiento, memoria, plataformas |
| **Graphics Programmer** | Rendering, shaders, iluminación |
| **AI Programmer** | Comportamiento de personajes, pathfinding |
| **Network Programmer** | Multijugador, servidores |
| **Tools Programmer** | Herramientas para el equipo |
| **UI Programmer** | Interfaz y menús |
| **Technical Artist** | Puente entre arte y programación (shaders, pipelines) |
| **Technical Designer** | Puente entre diseño y programación |
| **Generalista** | Un poco de todo; muy valorado en equipos chicos |

### Según tu experiencia previa
* **Si venís del desarrollo de software**: tu experiencia en backend es valiosa para **networking, herramientas, servicios en línea, telemetría y pipelines de build**. Mostrá proyectos de juegos, no solo de software general
* **Si venís del diseño o del arte**: los roles de **Technical Designer** o **Technical Artist** aprovechan las dos cosas
* **Si empezaste de cero**: un portfolio de juegos chicos terminados vale más que un título

### Portfolio técnico
* **Juegos jugables** (itch.io) y **repositorios** con código limpio y un README que explique la arquitectura
* **Demos técnicas** enfocadas: un sistema de IA, un shader, una herramienta, un multijugador simple
* **Explicar decisiones**: por qué se eligió una solución, qué alternativas se descartaron, qué se midió
* **Tu rol** claro en proyectos de equipo

### Pruebas técnicas y entrevistas
* Ejercicios típicos: matemática de vectores, estructuras de datos, implementar una mecánica en el motor, revisar código con problemas, preguntas de C# (valor vs. referencia, GC, eventos)
* Pensar en voz alta, preguntar los requisitos, considerar los casos límite
* Ser honesto con lo que no se sabe

### Comunidad
* Game jams (Global Game Jam, Ludum Dare, GMTK Game Jam)
* Contribuir a proyectos de código abierto (por ejemplo, Godot)
* Comunidades locales de desarrolladores

## Ejemplos resueltos

### Ejemplo resuelto: contar un proyecto en una entrevista (STAR)
* **Situación:** juego de plataformas en equipo de 2, 8 semanas
* **Tarea:** el salto se sentía injusto en playtests
* **Acción:** agregué coyote time y buffer de salto, con parámetros en el Inspector para ajustarlos con el diseñador
* **Resultado:** los saltos fallidos que los jugadores reportaban como "injustos" bajaron de 3 de 5 jugadores a 0 de 5

### Contraejemplo
* Un portfolio con 8 proyectos empezados, ninguno con build jugable: muestra entusiasmo, pero no capacidad de terminar

## Errores frecuentes
* Portfolio con tutoriales copiados
* Repositorios sin README ni explicación
* Proyectos enormes sin terminar en lugar de chicos y terminados

## Actividades prácticas
* [Ejercicios de PR21](../ejercicios/consignas/pr21/README.md) · [Resoluciones](../ejercicios/resultados/pr21/README.md)

## Criterios de evaluación
* Portfolio con proyectos terminados y decisiones explicadas
* Preparación para pruebas técnicas

## Bibliografía y material complementario
* IGDA — recursos de carrera ([igda.org](https://igda.org/))
* GDC Vault — charlas sobre carrera en programación de juegos

## Autoevaluación
1. ¿Qué hace un Tools Programmer?
2. ¿Qué tiene que tener el README de un proyecto de portfolio?
3. ¿Qué tipo de ejercicios aparecen en una prueba técnica?
4. Según tu experiencia previa, ¿qué rol te queda más cerca?
5. ¿Por qué un proyecto chico terminado vale más que uno grande sin terminar?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Hace herramientas para que el resto del equipo trabaje mejor: extensiones del editor, validadores, importadores, automatización de builds y pipelines de assets.
2. Qué es y cómo jugarlo (enlace al build), tu rol, la arquitectura (un diagrama simple), las decisiones importantes con alternativas descartadas y lo que aprendiste.
3. Ejercicios de programación (algoritmos, matemática de vectores), revisión de código con problemas, implementar una mecánica chica en un motor y preguntas de diseño de sistemas.
4. Respuesta personal. Ejemplo: quien viene de desarrollo web o backend suele estar cerca de herramientas, networking o UI; quien viene del arte técnico, de gráficos y shaders.
5. Porque terminar exige resolver lo difícil (menús, guardado, pulido, build, publicación) y demuestra que podés entregar; uno grande sin terminar no muestra eso.

</details>
