# PR05 — Matemática para videojuegos

> **Departamento:** Programación y Tecnología · **Profesor responsable:** Profesor de Matemática y Física · **Clases:** 5 · **Correlativas:** PR01
>
> **Objetivos de aprendizaje**
> * Usar vectores para posiciones, direcciones, velocidades y distancias
> * Usar trigonometría para ángulos, rotaciones y movimientos circulares
> * Entender matrices y espacios de coordenadas (local, mundo, pantalla)
> * Usar interpolación, curvas y rotaciones (quaternions) sin miedo
>
> **Conocimientos previos:** PR01; matemática de secundaria (se repasa lo necesario)
>
> **Nota del departamento:** esta materia es la base de la física, la cámara, la IA y los shaders. Si te cuesta, no la saltees: hacé los ejercicios con papel y lápiz **antes** de programarlos

## Clase 1 — Vectores

### Definición
* Un **vector** tiene **dirección** y **magnitud**. En un juego representa posiciones (punto), desplazamientos, velocidades y direcciones
* En Unity: `Vector2`, `Vector3`

### Operaciones
| Operación | Fórmula (2D) | Uso |
|---|---|---|
| Suma | (a.x + b.x, a.y + b.y) | Mover: posición + velocidad · tiempo |
| Resta | b − a | **Vector de A hacia B** |
| Escalar | k · (x, y) | Acelerar, invertir (k = −1) |
| Magnitud | √(x² + y²) | Distancia, rapidez |
| Normalizar | v / \|v\| | Dirección pura (magnitud 1) |

* **Distancia** entre A y B = |B − A|. Para comparar distancias se puede usar la **magnitud al cuadrado** (`sqrMagnitude`) y evitar la raíz
* **Problema clásico**: moverse en diagonal con input (1, 1) da magnitud √2 ≈ 1,41 → el personaje va 41 % más rápido en diagonal. Solución: normalizar (o limitar la magnitud a 1)

```csharp
Vector3 haciaJugador = jugador.position - transform.position;
float distancia = haciaJugador.magnitude;
Vector3 direccion = haciaJugador.normalized;
```

## Clase 2 — Producto punto y producto cruz

* **Producto punto** a · b = a.x·b.x + a.y·b.y (+ a.z·b.z) = |a|·|b|·cos(θ)
  * Con vectores normalizados da el **coseno del ángulo**: 1 = misma dirección, 0 = perpendiculares, −1 = opuestos
  * Usos: ¿el enemigo está **delante o detrás**? ¿Está dentro del **cono de visión**? ¿La superficie es **piso o pared** (normal · arriba)?
* **Producto cruz** (3D) a × b: vector **perpendicular** a ambos
  * Usos: saber si algo está a la **izquierda o derecha**; calcular normales; construir ejes de referencia

```csharp
// ¿Está el jugador dentro de un cono de visión de 90° (45° a cada lado)?
Vector3 aJugador = (jugador.position - transform.position).normalized;
bool loVe = Vector3.Dot(transform.forward, aJugador) > Mathf.Cos(45f * Mathf.Deg2Rad);
```

## Clase 3 — Trigonometría y ángulos

* En un círculo de radio 1: x = cos(θ), y = sin(θ)
* **Radianes**: 2π = 360°. Unity: `Mathf.Deg2Rad`, `Mathf.Rad2Deg`
* **Ángulo de un vector**: `Mathf.Atan2(y, x)` (devuelve el ángulo correcto en los cuatro cuadrantes)
* Usos:
  * Apuntar una torreta hacia un objetivo
  * Disparos en abanico (repartir ángulos)
  * Órbitas y movimientos circulares
  * Oscilaciones (`Mathf.Sin(Time.time * velocidad)` para que algo flote)

## Clase 4 — Espacios de coordenadas y matrices

* **Espacio local**: relativo al objeto (adelante del objeto es `Vector3.forward` en su espacio)
* **Espacio de mundo**: el sistema global de la escena
* **Espacio de pantalla y viewport**: píxeles de la pantalla / de 0 a 1
* Conversiones en Unity: `transform.TransformPoint`, `InverseTransformPoint`, `TransformDirection`, `Camera.ScreenToWorldPoint`, `WorldToScreenPoint`
* **Matrices**: una matriz 4×4 combina posición, rotación y escala (la *transformación*). Multiplicar matrices = encadenar transformaciones (por eso un hijo se mueve con su padre)
* No hace falta calcular matrices a mano en el día a día, pero sí entender **qué** hace el motor (y es imprescindible para shaders, PR13)

## Clase 5 — Interpolación, curvas y rotaciones

### Interpolación
* **Lerp**: `a + (b − a) · t`, con t entre 0 y 1
* **Easing**: curvas para que el movimiento acelere o desacelere (ease in, ease out, ease in-out). En Unity: `AnimationCurve` editable en el Inspector
* **Error frecuente**: `x = Lerp(x, objetivo, 0.1f)` cada frame. Se acerca de forma exponencial y **depende de los fps**. Versión independiente del framerate:
```csharp
// Suavizado exponencial independiente del framerate
float suavizado = 10f; // más alto = más rápido
x = Mathf.Lerp(x, objetivo, 1f - Mathf.Exp(-suavizado * Time.deltaTime));
```
* Alternativas: `Mathf.MoveTowards` (velocidad constante), `Mathf.SmoothDamp` (como un resorte amortiguado)

### Rotaciones
* **Ángulos de Euler** (x, y, z): intuitivos, pero sufren **gimbal lock** (se pierde un eje) y se interpolan mal
* **Quaternions**: representación de rotaciones que se interpola bien y no sufre gimbal lock. No hace falta entender su matemática interna para usarlos:
```csharp
Quaternion mirar = Quaternion.LookRotation(direccion);
transform.rotation = Quaternion.RotateTowards(transform.rotation, mirar, gradosPorSegundo * Time.deltaTime);
```
* Componer rotaciones: `rotacionA * rotacionB` (el orden importa)

## Ejemplos resueltos

### Ejemplo resuelto: ¿el enemigo está detrás del jugador?
* Jugador en (0, 0, 0) mirando hacia (0, 0, 1); enemigo en (1, 0, −2)
* Dirección al enemigo: (1, 0, −2) / √5 ≈ (0,447; 0; −0,894)
* Producto punto con (0, 0, 1) = **−0,894** → negativo: está **detrás** (≈ 153°)
* Uso: un ataque por la espalda que hace doble daño si el punto es menor que −0,5

### Ejemplo en un juego
* En los juegos de sigilo, los conos de visión de los guardias se resuelven con este mismo producto punto más un raycast para las paredes

### Contraejemplo
```csharp
transform.position += new Vector3(h, 0, v) * velocidad * Time.deltaTime;  // sin normalizar
```
En diagonal, el personaje va un 41 % más rápido. Correcto: `Vector3.ClampMagnitude(new Vector3(h, 0, v), 1f)`.

## Errores frecuentes
* No normalizar el input (más velocidad en diagonal)
* Usar grados donde se esperan radianes (`Mathf.Sin` recibe radianes)
* `Lerp` con t constante cada frame (depende de los fps)
* Modificar los ángulos de Euler de a uno y obtener rotaciones extrañas
* Comparar distancias con raíz cuadrada cuando alcanza con el cuadrado

## Actividades prácticas
* [Ejercicios de PR05](../ejercicios/consignas/pr05/README.md) · [Resoluciones](../ejercicios/resultados/pr05/README.md)

## Criterios de evaluación
* Cálculos correctos, con el procedimiento explicado
* Elección de la herramienta matemática adecuada a cada problema
* Código independiente del framerate

## Bibliografía y material complementario
* Libro: *Essential Mathematics for Games and Interactive Applications* — James Van Verth y Lars Bishop
* Libro: *3D Math Primer for Graphics and Game Development* — Fletcher Dunn e Ian Parberry ([versión en línea gratuita](https://gamemath.com/))
* Freya Holmér — clases de matemática para desarrolladores de juegos (YouTube)
* [Unity — Vector3](https://docs.unity3d.com/ScriptReference/Vector3.html) · [Quaternion](https://docs.unity3d.com/ScriptReference/Quaternion.html)

## Autoevaluación
1. ¿Cómo obtenés la dirección de A hacia B?
2. ¿Qué significa que el producto punto de dos vectores normalizados sea 0?
3. ¿Por qué un personaje puede moverse más rápido en diagonal y cómo se corrige?
4. ¿Qué devuelve `Atan2` y por qué se usa en lugar de `Atan`?
5. ¿Por qué `Lerp(x, objetivo, 0.1f)` cada frame depende de los fps?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Restando: `B − A` da el vector de A a B; normalizándolo queda solo la dirección.
2. Que son **perpendiculares** (90°): ninguno está "adelante" del otro.
3. Porque el vector (1, 1) mide √2 ≈ 1,41: se mueve un 41 % más rápido. Se corrige normalizando el input o limitando su magnitud a 1.
4. El ángulo (en radianes) de un vector a partir de sus componentes `y` y `x`. `Atan(y / x)` no distingue cuadrantes opuestos (por ejemplo, (1, 1) y (−1, −1) dan lo mismo) y falla con x = 0; `Atan2` usa los signos de ambos.
5. Porque se acerca un 10 % por **frame**: a 144 fps se aplica 144 veces por segundo y a 30 fps, 30 veces, así que llega antes con más fps. Se corrige con `1 − exp(−k · deltaTime)`.

</details>
