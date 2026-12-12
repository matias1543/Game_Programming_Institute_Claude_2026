# PR15 — Optimización y profiling

> **Departamento:** Programación y Tecnología · **Profesor responsable:** Profesor de Optimización y Rendimiento · **Clases:** 3 · **Correlativas:** PR03, PR09
>
> **Objetivos de aprendizaje**
> * **Medir antes de optimizar** con el Profiler
> * Entender los presupuestos de tiempo (CPU, GPU) y memoria
> * Reducir la basura de memoria y los tirones del garbage collector
> * Conocer las herramientas de alto rendimiento de Unity (Jobs, Burst, ECS) y cuándo usarlas
>
> **Conocimientos previos:** PR03, PR09

## Clase 1 — Medir

* **Regla de oro**: no se optimiza a ojo. Se **mide**, se identifica el cuello de botella, se cambia **una** cosa y se vuelve a medir
* **Presupuesto por frame**: 60 fps = 16,6 ms; 30 fps = 33,3 ms; 120 fps = 8,3 ms. Ese tiempo se reparte entre lógica, física, animación, renderizado, etc.
* **¿CPU o GPU?** Si la GPU está esperando a la CPU, optimizar shaders no sirve, y viceversa
* **Herramientas de Unity**:
  * **Profiler** (CPU, GPU, memoria, renderizado, física, audio)
  * **Profile Analyzer** (comparar capturas)
  * **Memory Profiler** (qué ocupa memoria)
  * **Frame Debugger** (cómo se dibuja cada frame)
* **Medir en el dispositivo real** (un build, no el editor): el editor agrega su propio costo
* **Marcadores propios**:
```csharp
using Unity.Profiling;

private static readonly ProfilerMarker marcadorIA = new("IA.Actualizar");

private void Update()
{
    using (marcadorIA.Auto())
    {
        ActualizarIA();
    }
}
```

## Clase 2 — CPU y memoria

### Problemas frecuentes y soluciones
| Problema | Síntoma | Solución |
|---|---|---|
| **Basura de memoria** (asignaciones cada frame) | Picos periódicos (GC) | Reutilizar listas, object pooling, evitar LINQ, `string` concatenados y lambdas que capturan variables en código caliente |
| **Búsquedas en Update** | CPU alta | Cachear referencias en `Awake` |
| **Algoritmos O(n²)** | Crece mal con la cantidad de objetos | Partición espacial, estructuras adecuadas (PR03) |
| **Demasiados `Update`** | Miles de componentes con `Update` | Un administrador que actualiza a todos; actualizar cada N frames lo que no necesita precisión |
| **Física costosa** | Tiempo alto en física | Colliders primitivos, matriz de capas, menos Rigidbodies activos |
| **Instantiate/Destroy frecuentes** | Picos al crear objetos | Object pooling (PR09) |

* El **Incremental GC** de Unity reparte el trabajo del recolector en varios frames y reduce los picos, pero **no** reemplaza no generar basura

## Clase 3 — GPU, assets y alto rendimiento

### GPU
* Draw calls, batching, overdraw, resolución de sombras, post-procesado (PR13)
* **LOD** (*level of detail*): modelos más simples a distancia
* **Occlusion culling**: no dibujar lo que está tapado

### Assets
* Compresión de texturas por plataforma, mipmaps, tamaño de atlas
* Audio comprimido y en streaming (ver la carrera de Game Audio)
* Carga de contenido bajo demanda: **Addressables**

### Alto rendimiento
* **C# Job System**: trabajo en varios núcleos
* **Burst Compiler**: compila un subconjunto de C# a código nativo muy rápido
* **ECS / DOTS** (Entities): arquitectura orientada a datos para decenas de miles de entidades
* **Cuándo sí**: simulaciones masivas (multitudes, partículas lógicas, RTS). **Cuándo no**: la mayoría de los juegos indie, donde el costo de complejidad no se justifica

## Ejemplos resueltos

### Ejemplo resuelto: presupuesto de un frame
A 60 fps hay **16,6 ms**. Un reparto de ejemplo para un juego de acción:

| Parte | Presupuesto |
|---|---|
| Scripts de juego | 4 ms |
| Física | 3 ms |
| Animación | 2 ms |
| Render (CPU) | 4 ms |
| Margen | 3,6 ms |

Si el Profiler muestra scripts en 9 ms, ya se sabe dónde buscar.

### Ejemplo en un juego
* Los juegos con miles de unidades (estrategia, simulación de multitudes) usan arquitecturas orientadas a datos; un juego de plataformas con 30 enemigos no lo necesita

### Contraejemplo
* "Optimizar" reemplazando todos los `foreach` por `for` sin haber medido: el cuello de botella real era la GPU

## Errores frecuentes
* Optimizar sin medir ("seguro que es la IA")
* Medir en el editor y no en el build
* Micro-optimizaciones que complican el código sin efecto visible
* Ignorar la basura de memoria hasta que el juego tironea en el dispositivo
* Adoptar ECS en un juego chico

## Actividades prácticas
* [Ejercicios de PR15](../ejercicios/consignas/pr15/README.md) · [Resoluciones](../ejercicios/resultados/pr15/README.md)
* Plantilla: [informe de profiling](../plantillas/informe-profiling.md)

## Criterios de evaluación
* Mediciones antes y después, en un build
* Cuello de botella identificado correctamente
* Mejora significativa sin pérdida de legibilidad injustificada

## Bibliografía y material complementario
* Unity — *Ultimate guide to profiling Unity games* (e-book gratuito de Unity)
* [Unity Manual — Profiler](https://docs.unity3d.com/Manual/Profiler.html)
* [Unity — Burst](https://docs.unity3d.com/Packages/com.unity.burst@latest) · [Entities](https://docs.unity3d.com/Packages/com.unity.entities@latest)
* Nystrom, R. — *Game Programming Patterns*, sección *Optimization Patterns* (Data Locality, Dirty Flag, Object Pool, Spatial Partition)

## Autoevaluación
1. ¿Cuántos milisegundos hay por frame a 60 fps?
2. ¿Por qué no se mide el rendimiento en el editor?
3. Nombrá tres fuentes de basura de memoria en código que corre cada frame.
4. ¿Cómo sabés si el cuello de botella es la CPU o la GPU?
5. ¿Cuándo vale la pena usar ECS?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. 1000 / 60 ≈ **16,6 ms**.
2. Porque el editor agrega su propio costo (inspector, escena, verificaciones) y compila distinto: los números no representan el juego real. Se mide en un build de desarrollo.
3. Concatenar strings (por ejemplo, textos de la UI), LINQ y lambdas que capturan variables, y llamadas que devuelven arreglos nuevos (`GetComponents`, `FindObjectsByType`, `RaycastAll`). También: `new` de clases en cada frame.
4. Comparando los tiempos de CPU y GPU en el Profiler: si la CPU tarda más que el frame y la GPU espera, es CPU; si la CPU espera a la GPU, es GPU. Otra prueba: bajar la resolución; si mejora mucho, es GPU.
5. Cuando hay decenas de miles de entidades parecidas y el resto de las optimizaciones no alcanzan; en un juego chico, agrega complejidad sin beneficio.

</details>
