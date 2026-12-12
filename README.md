# Carrera de Desarrollo y Programación de Videojuegos

**Departamento de Programación y Tecnología** — Instituto de Artes, Tecnología y Producción de Videojuegos.

Formación en programación de videojuegos desde cero hasta nivel profesional: C#, algoritmos, matemática para juegos, Unity, física, gameplay, arquitectura y patrones (sin sobreingeniería), sistemas, inteligencia artificial, guardado, shaders, herramientas, optimización, testing, multijugador, Godot y Unreal, motores por dentro y publicación, con un proyecto integrador evaluado por un comité de profesores.

* **Duración:** 76 clases de 3 hs + 2 seminarios (≈ 9 meses y medio, 2 clases por semana) · [Cronograma](contenido/cronograma.md)
* **Estructura:** 4 niveles con proyecto de nivel y 23 materias con correlatividades · [Plan de estudios](contenido/plan-de-estudios.md)
* **Perfil de ingreso:** abierto, sin requisitos: desde quien nunca programó hasta quien programa en otros ámbitos (con **examen de suficiencia** para avanzar más rápido). La [evaluación diagnóstica](contenido/evaluacion-diagnostica.md) define la [ruta de cada estudiante](contenido/plan-de-estudios.md#rutas-según-la-experiencia-previa)
* **Principios:** aprender Unity no es aprender a desarrollar juegos; no se entregan sistemas completos para copiar (guía, pseudocódigo y fragmentos); un patrón se usa solo cuando resuelve un problema real
* **Herramientas:** .NET y C#, Unity 6, Git, Godot 4, Unreal Engine 5, MonoGame o raylib
* **Salida laboral:** Gameplay Programmer, Tools Programmer, AI Programmer, Graphics Programmer, Network Programmer, Engine Programmer, Technical Designer, desarrollo independiente

## Cómo usar este repositorio

```
contenido/                 plan de estudios y teoría de cada materia
ejercicios/consignas/      trabajos prácticos por materia (ejN.md)
ejercicios/resultados/     resoluciones de referencia y scripts de verificación (modo examen: intentá primero)
plantillas/                code review, reporte de bug, ADR, informe de profiling, plan técnico, registro de progreso...
ENTREGAS.md                cómo entregar
```

* Cada materia indica **departamento, profesor responsable, correlativas, objetivos y conocimientos previos**, y termina con errores frecuentes, actividades, criterios de evaluación, bibliografía y autoevaluación
* [Plan de estudios](contenido/plan-de-estudios.md) · [Cronograma](contenido/cronograma.md) · [Evaluación y rúbricas](contenido/evaluacion.md) · [Glosario](contenido/glosario.md) · [Bibliografía](contenido/bibliografia.md) · [Plantillas](plantillas/README.md) · [Resoluciones](ejercicios/resultados/README.md) · [Cómo entregar](ENTREGAS.md)
* Otras carreras de la academia: [Game Design](https://github.com/matias1543/Game_Design_Institute_Claude_2026) · [Pixel Art](https://github.com/matias1543/Pixel_Art_Game_Institute_Claude_2026) · [Game Audio](https://github.com/matias1543/Game_Audio_Institute_Claude_2026)

## Programa


## Nivel 1 — Fundamentos

### [PR00 — Evaluación diagnóstica](contenido/evaluacion-diagnostica.md)
* [Trabajos prácticos](ejercicios/consignas/diagnostico/README.md) · [Resoluciones](ejercicios/resultados/diagnostico/README.md)

### [PR01 — Fundamentos de programación con C#](contenido/pr01-fundamentos-programacion.md)
* [Clase 1 — Qué es programar](contenido/pr01-fundamentos-programacion.md#clase-1--qué-es-programar)
* [Clase 2 — Variables, tipos y operadores](contenido/pr01-fundamentos-programacion.md#clase-2--variables-tipos-y-operadores)
* [Clase 3 — Condicionales](contenido/pr01-fundamentos-programacion.md#clase-3--condicionales)
* [Clase 4 — Ciclos](contenido/pr01-fundamentos-programacion.md#clase-4--ciclos)
* [Clase 5 — Funciones](contenido/pr01-fundamentos-programacion.md#clase-5--funciones)
* [Clase 6 — Colecciones y depuración](contenido/pr01-fundamentos-programacion.md#clase-6--colecciones-y-depuración)
* [Trabajos prácticos](ejercicios/consignas/pr01/README.md) · [Resoluciones](ejercicios/resultados/pr01/README.md)

### [PR02 — Programación orientada a objetos y C# intermedio](contenido/pr02-poo-csharp.md)
* [Clase 1 — Clases y objetos](contenido/pr02-poo-csharp.md#clase-1--clases-y-objetos)
* [Clase 2 — Herencia, interfaces y polimorfismo](contenido/pr02-poo-csharp.md#clase-2--herencia-interfaces-y-polimorfismo)
* [Clase 3 — Valor vs. referencia, enums y structs](contenido/pr02-poo-csharp.md#clase-3--valor-vs-referencia-enums-y-structs)
* [Clase 4 — Genéricos, delegados, eventos y LINQ](contenido/pr02-poo-csharp.md#clase-4--genéricos-delegados-eventos-y-linq)
* [Trabajos prácticos](ejercicios/consignas/pr02/README.md) · [Resoluciones](ejercicios/resultados/pr02/README.md)

### [PR03 — Algoritmos y estructuras de datos](contenido/pr03-algoritmos.md)
* [Clase 1 — Complejidad y estructuras básicas](contenido/pr03-algoritmos.md#clase-1--complejidad-y-estructuras-básicas)
* [Clase 2 — Búsqueda en grillas y grafos](contenido/pr03-algoritmos.md#clase-2--búsqueda-en-grillas-y-grafos)
* [Clase 3 — Otras técnicas frecuentes](contenido/pr03-algoritmos.md#clase-3--otras-técnicas-frecuentes)
* [Trabajos prácticos](ejercicios/consignas/pr03/README.md) · [Resoluciones](ejercicios/resultados/pr03/README.md)

### [PR04 — Control de versiones y flujo de trabajo](contenido/pr04-git.md)
* [Clase 1 — Git básico](contenido/pr04-git.md#clase-1--git-básico)
* [Clase 2 — Ramas, equipos y proyectos de juego](contenido/pr04-git.md#clase-2--ramas-equipos-y-proyectos-de-juego)
* [Trabajos prácticos](ejercicios/consignas/pr04/README.md) · [Resoluciones](ejercicios/resultados/pr04/README.md)

### [PR05 — Matemática para videojuegos](contenido/pr05-matematica.md)
* [Clase 1 — Vectores](contenido/pr05-matematica.md#clase-1--vectores)
* [Clase 2 — Producto punto y producto cruz](contenido/pr05-matematica.md#clase-2--producto-punto-y-producto-cruz)
* [Clase 3 — Trigonometría y ángulos](contenido/pr05-matematica.md#clase-3--trigonometría-y-ángulos)
* [Clase 4 — Espacios de coordenadas y matrices](contenido/pr05-matematica.md#clase-4--espacios-de-coordenadas-y-matrices)
* [Clase 5 — Interpolación, curvas y rotaciones](contenido/pr05-matematica.md#clase-5--interpolación-curvas-y-rotaciones)
* [Trabajos prácticos](ejercicios/consignas/pr05/README.md) · [Resoluciones](ejercicios/resultados/pr05/README.md)

## Nivel 2 — Programación de gameplay

### [PR06 — Unity: fundamentos del motor](contenido/pr06-unity-fundamentos.md)
* [Clase 1 — El game loop: un juego no es una aplicación](contenido/pr06-unity-fundamentos.md#clase-1--el-game-loop-un-juego-no-es-una-aplicación)
* [Clase 2 — GameObjects, componentes y prefabs](contenido/pr06-unity-fundamentos.md#clase-2--gameobjects-componentes-y-prefabs)
* [Clase 3 — Ciclo de vida y tiempo](contenido/pr06-unity-fundamentos.md#clase-3--ciclo-de-vida-y-tiempo)
* [Clase 4 — Referencias, búsqueda y organización](contenido/pr06-unity-fundamentos.md#clase-4--referencias-búsqueda-y-organización)
* [Trabajos prácticos](ejercicios/consignas/pr06/README.md) · [Resoluciones](ejercicios/resultados/pr06/README.md)

### [PR07 — Física y colisiones](contenido/pr07-fisica.md)
* [Clase 1 — Cómo simula la física un motor](contenido/pr07-fisica.md#clase-1--cómo-simula-la-física-un-motor)
* [Clase 2 — Cuerpos y colliders](contenido/pr07-fisica.md#clase-2--cuerpos-y-colliders)
* [Clase 3 — Triggers, capas y consultas](contenido/pr07-fisica.md#clase-3--triggers-capas-y-consultas)
* [Trabajos prácticos](ejercicios/consignas/pr07/README.md) · [Resoluciones](ejercicios/resultados/pr07/README.md)

### [PR08 — Programación de gameplay](contenido/pr08-gameplay.md)
* [Clase 1 — Input](contenido/pr08-gameplay.md#clase-1--input)
* [Clase 2 — Movimiento de personajes](contenido/pr08-gameplay.md#clase-2--movimiento-de-personajes)
* [Clase 3 — Cámaras](contenido/pr08-gameplay.md#clase-3--cámaras)
* [Clase 4 — Feedback y juice desde el código](contenido/pr08-gameplay.md#clase-4--feedback-y-juice-desde-el-código)
* [Trabajos prácticos](ejercicios/consignas/pr08/README.md) · [Resoluciones](ejercicios/resultados/pr08/README.md)

### [PR09 — Arquitectura y patrones](contenido/pr09-arquitectura.md)
* [Clase 1 — Principios: simple primero](contenido/pr09-arquitectura.md#clase-1--principios-simple-primero)
* [Clase 2 — Máquinas de estado](contenido/pr09-arquitectura.md#clase-2--máquinas-de-estado)
* [Clase 3 — Eventos y comunicación entre sistemas](contenido/pr09-arquitectura.md#clase-3--eventos-y-comunicación-entre-sistemas)
* [Clase 4 — Datos: ScriptableObjects, prefabs y configuración](contenido/pr09-arquitectura.md#clase-4--datos-scriptableobjects-prefabs-y-configuración)
* [Clase 5 — Otros patrones frecuentes](contenido/pr09-arquitectura.md#clase-5--otros-patrones-frecuentes)
* [Trabajos prácticos](ejercicios/consignas/pr09/README.md) · [Resoluciones](ejercicios/resultados/pr09/README.md)

### [PR10 — Sistemas de gameplay](contenido/pr10-sistemas.md)
* [Clase 1 — Interacción y vida](contenido/pr10-sistemas.md#clase-1--interacción-y-vida)
* [Clase 2 — Combate](contenido/pr10-sistemas.md#clase-2--combate)
* [Clase 3 — Inventario](contenido/pr10-sistemas.md#clase-3--inventario)
* [Clase 4 — UI desde el código](contenido/pr10-sistemas.md#clase-4--ui-desde-el-código)
* [Trabajos prácticos](ejercicios/consignas/pr10/README.md) · [Resoluciones](ejercicios/resultados/pr10/README.md)

### [PR11 — Inteligencia artificial](contenido/pr11-ia.md)
* [Clase 1 — Qué es la IA de juegos](contenido/pr11-ia.md#clase-1--qué-es-la-ia-de-juegos)
* [Clase 2 — Decisión](contenido/pr11-ia.md#clase-2--decisión)
* [Clase 3 — Movimiento y pathfinding](contenido/pr11-ia.md#clase-3--movimiento-y-pathfinding)
* [Clase 4 — Percepción y legibilidad](contenido/pr11-ia.md#clase-4--percepción-y-legibilidad)
* [Trabajos prácticos](ejercicios/consignas/pr11/README.md) · [Resoluciones](ejercicios/resultados/pr11/README.md)

### [PR12 — Persistencia de datos y guardado](contenido/pr12-persistencia.md)
* [Clase 1 — Qué guardar y cómo](contenido/pr12-persistencia.md#clase-1--qué-guardar-y-cómo)
* [Clase 2 — Guardado robusto](contenido/pr12-persistencia.md#clase-2--guardado-robusto)
* [Trabajos prácticos](ejercicios/consignas/pr12/README.md) · [Resoluciones](ejercicios/resultados/pr12/README.md)

## Nivel 3 — Técnicas avanzadas

### [PR13 — Programación gráfica y shaders](contenido/pr13-graficos-shaders.md)
* [Clase 1 — El pipeline gráfico](contenido/pr13-graficos-shaders.md#clase-1--el-pipeline-gráfico)
* [Clase 2 — Shaders: vértice y fragmento](contenido/pr13-graficos-shaders.md#clase-2--shaders-vértice-y-fragmento)
* [Clase 3 — Efectos frecuentes](contenido/pr13-graficos-shaders.md#clase-3--efectos-frecuentes)
* [Clase 4 — Post-procesado y costo](contenido/pr13-graficos-shaders.md#clase-4--post-procesado-y-costo)
* [Trabajos prácticos](ejercicios/consignas/pr13/README.md) · [Resoluciones](ejercicios/resultados/pr13/README.md)

### [PR14 — Herramientas y extensión del editor](contenido/pr14-herramientas.md)
* [Clase 1 — Por qué y cuándo hacer herramientas](contenido/pr14-herramientas.md#clase-1--por-qué-y-cuándo-hacer-herramientas)
* [Clase 2 — Inspectores, ventanas y automatización](contenido/pr14-herramientas.md#clase-2--inspectores-ventanas-y-automatización)
* [Trabajos prácticos](ejercicios/consignas/pr14/README.md) · [Resoluciones](ejercicios/resultados/pr14/README.md)

### [PR15 — Optimización y profiling](contenido/pr15-optimizacion.md)
* [Clase 1 — Medir](contenido/pr15-optimizacion.md#clase-1--medir)
* [Clase 2 — CPU y memoria](contenido/pr15-optimizacion.md#clase-2--cpu-y-memoria)
* [Clase 3 — GPU, assets y alto rendimiento](contenido/pr15-optimizacion.md#clase-3--gpu-assets-y-alto-rendimiento)
* [Trabajos prácticos](ejercicios/consignas/pr15/README.md) · [Resoluciones](ejercicios/resultados/pr15/README.md)

### [PR16 — Testing y debugging](contenido/pr16-testing-debugging.md)
* [Clase 1 — Debugging sistemático](contenido/pr16-testing-debugging.md#clase-1--debugging-sistemático)
* [Clase 2 — Tests automáticos](contenido/pr16-testing-debugging.md#clase-2--tests-automáticos)
* [Trabajos prácticos](ejercicios/consignas/pr16/README.md) · [Resoluciones](ejercicios/resultados/pr16/README.md)

### [PR17 — Networking y multiplayer](contenido/pr17-networking.md)
* [Clase 1 — Problemas y conceptos](contenido/pr17-networking.md#clase-1--problemas-y-conceptos)
* [Clase 2 — Topologías y modelos](contenido/pr17-networking.md#clase-2--topologías-y-modelos)
* [Clase 3 — Netcode for GameObjects](contenido/pr17-networking.md#clase-3--netcode-for-gameobjects)
* [Clase 4 — Diseño y alcance](contenido/pr17-networking.md#clase-4--diseño-y-alcance)
* [Trabajos prácticos](ejercicios/consignas/pr17/README.md) · [Resoluciones](ejercicios/resultados/pr17/README.md)

### [PR18 — Otros motores: Godot y Unreal](contenido/pr18-otros-motores.md)
* [Clase 1 — Godot](contenido/pr18-otros-motores.md#clase-1--godot)
* [Clase 2 — Unreal Engine](contenido/pr18-otros-motores.md#clase-2--unreal-engine)
* [Clase 3 — Elegir motor](contenido/pr18-otros-motores.md#clase-3--elegir-motor)
* [Trabajos prácticos](ejercicios/consignas/pr18/README.md) · [Resoluciones](ejercicios/resultados/pr18/README.md)

### [PR19 — Cómo funciona un motor por dentro](contenido/pr19-motores-por-dentro.md)
* [Clase 1 — Subsistemas y datos](contenido/pr19-motores-por-dentro.md#clase-1--subsistemas-y-datos)
* [Clase 2 — Un motor mínimo](contenido/pr19-motores-por-dentro.md#clase-2--un-motor-mínimo)
* [Trabajos prácticos](ejercicios/consignas/pr19/README.md) · [Resoluciones](ejercicios/resultados/pr19/README.md)

## Nivel 4 — Profesionalización

### [PR20 — Builds, plataformas y publicación técnica](contenido/pr20-builds-publicacion.md)
* [Clase 1 — Builds y plataformas](contenido/pr20-builds-publicacion.md#clase-1--builds-y-plataformas)
* [Clase 2 — Versionado, automatización y publicación](contenido/pr20-builds-publicacion.md#clase-2--versionado-automatización-y-publicación)
* [Trabajos prácticos](ejercicios/consignas/pr20/README.md) · [Resoluciones](ejercicios/resultados/pr20/README.md)

### [PR21 — La profesión del programador de videojuegos](contenido/pr21-profesion.md)
* [Clase 1 — Roles, portfolio y entrevistas](contenido/pr21-profesion.md#clase-1--roles-portfolio-y-entrevistas)
* [Trabajos prácticos](ejercicios/consignas/pr21/README.md) · [Resoluciones](ejercicios/resultados/pr21/README.md)

### [PR22 — Proyecto integrador](contenido/pr22-proyecto-integrador.md)
* [Proyectos de nivel previos](contenido/pr22-proyecto-integrador.md#proyectos-de-nivel-previos)
* [El proyecto final](contenido/pr22-proyecto-integrador.md#el-proyecto-final)
* [Seminarios](contenido/pr22-proyecto-integrador.md#seminarios)
* [Evaluación](contenido/pr22-proyecto-integrador.md#evaluación)

## Anexos
* [Plan de estudios y correlatividades](contenido/plan-de-estudios.md)
* [Cronograma clase por clase](contenido/cronograma.md)
* [Evaluación y rúbricas](contenido/evaluacion.md)
* [Glosario](contenido/glosario.md)
* [Bibliografía y recursos](contenido/bibliografia.md)
* [Plantillas](plantillas/README.md)
