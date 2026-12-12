# PR13 — Programación gráfica y shaders

> **Departamento:** Programación y Tecnología (en conjunto con Animación y Arte Técnico) · **Profesor responsable:** Profesor de Programación Gráfica · **Clases:** 4 · **Correlativas:** PR05, PR06
>
> **Objetivos de aprendizaje**
> * Entender cómo se dibuja un frame: el pipeline gráfico y el rol de la GPU
> * Escribir shaders con Shader Graph y entender el HLSL que hay detrás
> * Crear efectos frecuentes: flash, disolución, contorno, agua, post-procesado
> * Conocer el costo de cada efecto
>
> **Conocimientos previos:** PR05 (vectores, espacios de coordenadas), PR06
>
> **Nota del departamento:** si venís del arte, esta materia te puede resultar más natural que la lógica pura: un shader es "pintar con matemática". Shader Graph permite hacer casi todo sin escribir código

## Clase 1 — El pipeline gráfico

* La **GPU** procesa miles de vértices y millones de píxeles **en paralelo**: cada uno se calcula de forma independiente
* Etapas simplificadas:
  1. **Vértices**: cada vértice del modelo se transforma de espacio de objeto → mundo → cámara → pantalla (matrices, PR05)
  2. **Rasterización**: los triángulos se convierten en fragmentos (candidatos a píxel)
  3. **Fragmentos**: se calcula el color de cada uno (texturas, luces)
  4. **Mezcla y profundidad**: transparencias, qué está delante
* **Render pipelines de Unity**: **URP** (multiplataforma, el recomendado para la mayoría de los proyectos) y **HDRP** (alta fidelidad, PC y consolas). El pipeline integrado (*Built-in*) es el sistema antiguo
* **Draw calls** y **batching**: cada pedido de dibujo tiene un costo en la CPU; agrupar objetos que comparten material lo reduce (SRP Batcher, GPU instancing)

## Clase 2 — Shaders: vértice y fragmento

* Un **shader** es un programa que corre en la GPU
  * **Vertex shader**: puede desplazar vértices (pasto que se mueve, olas)
  * **Fragment (pixel) shader**: decide el color de cada píxel
* **Shader Graph**: editor visual de nodos (URP/HDRP). Conceptos: UV, tiempo, texturas, operaciones matemáticas, *Lerp*, *Step*, *Fresnel*
* **HLSL**: el lenguaje que hay debajo. Leerlo ayuda a entender los nodos y a escribir funciones propias (*Custom Function* node)

**Ejemplo de lógica (flash de daño):**
```
color_textura = muestrear(textura, uv)
color_final = mezclar(color_textura, color_flash, intensidad)   // intensidad: propiedad expuesta
```
* Desde C#: `material.SetFloat("_Intensidad", 1f)`. Para no duplicar materiales por objeto: **MaterialPropertyBlock**

## Clase 3 — Efectos frecuentes

| Efecto | Idea | Nodos o técnicas clave |
|---|---|---|
| **Disolución** | Descartar píxeles según un ruido y un umbral | Noise + Step/Alpha Clip, borde brillante |
| **Contorno** | Silueta alrededor del objeto | Inverted hull (2D: muestrear vecinos) |
| **Fresnel / rim light** | Brillo en los bordes según el ángulo de visión | Fresnel Effect |
| **Agua simple** | Ondas, desplazamiento de UV, profundidad | Time + Sine, Scene Depth |
| **Hologramas / escudos** | Transparencia, líneas que se desplazan | Fresnel + UV scroll |
| **Desplazamiento de vértices** | Pasto, banderas | Posición + Time + Noise en el vertex |

## Clase 4 — Post-procesado y costo

* **Post-procesado** (URP: *Volumes*): bloom, corrección de color, viñeta, profundidad de campo, motion blur
* **Partículas**: **Particle System** (CPU, versátil) y **VFX Graph** (GPU, miles de partículas; requiere hardware compatible)
* **Costo**:
  * Los fragment shaders se ejecutan **por píxel**: un efecto en pantalla completa cuesta mucho más en 4K
  * **Overdraw**: muchas capas transparentes una sobre otra (partículas)
  * Texturas grandes, muestreos múltiples
* **Medir** con el **Frame Debugger** y el profiler de GPU (PR15)

## Ejemplos resueltos

### Ejemplo resuelto: costo por resolución
* Un efecto de pantalla completa ejecuta su fragment shader **una vez por píxel**
* 1080p: 1920 × 1080 ≈ **2,07 millones** de píxeles · 4K: 3840 × 2160 ≈ **8,29 millones** → 4 veces más trabajo por frame
* Por eso muchos juegos calculan efectos caros (bloom, oclusión ambiental) a la mitad de la resolución y los escalan

### Ejemplo en un juego
* El flash blanco al recibir daño y la disolución al morir son efectos muy comunes porque comunican mucho con un costo bajo: un parámetro y una interpolación

### Contraejemplo
```csharp
GetComponent<Renderer>().material.color = Color.red;
```
`.material` crea una **copia** del material para ese objeto: rompe la agrupación de draw calls y deja materiales sin liberar. Correcto: `MaterialPropertyBlock`.

## Errores frecuentes
* Crear un material nuevo por objeto al cambiar propiedades desde código (`renderer.material` duplica el material)
* Efectos de pantalla completa sin medir su costo
* Muchas transparencias superpuestas
* Mezclar shaders de distintos render pipelines

## Actividades prácticas
* [Ejercicios de PR13](../ejercicios/consignas/pr13/README.md) · [Resoluciones](../ejercicios/resultados/pr13/README.md)

## Criterios de evaluación
* Comprensión del pipeline y de cada etapa
* Efectos funcionando, con propiedades expuestas
* Conciencia del costo y medición

## Bibliografía y material complementario
* [Unity — Shader Graph](https://docs.unity3d.com/Packages/com.unity.shadergraph@latest)
* [The Book of Shaders](https://thebookofshaders.com/?lan=es) (fragment shaders, en español)
* Freya Holmér — *Shaders for Game Devs* (curso en video)
* Libro: *Real-Time Rendering* — Akenine-Möller, Haines y Hoffman (referencia avanzada)
* [Catlike Coding — tutoriales de rendering en Unity](https://catlikecoding.com/unity/tutorials/)

## Autoevaluación
1. ¿Qué hace el vertex shader y qué hace el fragment shader?
2. ¿Por qué un efecto de pantalla completa cuesta más en 4K?
3. ¿Qué es un draw call y cómo se reducen?
4. ¿Qué problema evita un MaterialPropertyBlock?
5. Describí la lógica de un shader de disolución.

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. El **vertex shader** procesa cada vértice: lo transforma a la posición en pantalla (y puede deformarlo). El **fragment shader** calcula el color de cada fragmento (píxel candidato) del triángulo.
2. Porque se ejecuta una vez por píxel: 4K tiene 4 veces los píxeles de 1080p, así que el efecto cuesta unas 4 veces más.
3. Una orden de la CPU a la GPU para dibujar algo con un estado (malla, material). Se reducen compartiendo materiales, con el SRP Batcher, con instancing, combinando mallas estáticas y con atlas de texturas.
4. Evita crear una copia del material por objeto al cambiar una propiedad: se conserva la agrupación y no se acumulan materiales en memoria.
5. Se compara un valor de ruido por píxel con un umbral: los píxeles con ruido menor que el umbral se descartan (alpha clip). Al subir el umbral de 0 a 1, el objeto desaparece de forma irregular; una franja justo arriba del umbral se pinta con un color brillante como borde.

</details>
