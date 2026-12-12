# PR06 — Unity: fundamentos del motor

> **Departamento:** Programación y Tecnología · **Profesor responsable:** Profesor especializado en Unity · **Clases:** 4 · **Correlativas:** PR02, PR04
>
> **Objetivos de aprendizaje**
> * Entender qué es un game loop y por qué un juego no funciona como una aplicación
> * Usar la arquitectura de componentes de Unity: GameObjects, componentes, prefabs y escenas
> * Conocer el ciclo de vida de un `MonoBehaviour` y el manejo del tiempo
> * Organizar un proyecto de Unity
>
> **Conocimientos previos:** PR02, PR04

## Clase 1 — El game loop: un juego no es una aplicación

### Definición
* Un **game loop** es un ciclo que se repite muchas veces por segundo, haga algo el jugador o no:
```
mientras el juego corre:
    leer el input
    actualizar el mundo (lógica, física, IA, animación)
    dibujar
```
* Cada vuelta es un **frame**. A 60 fps hay ≈ 16,6 ms para todo

### Diferencias con una aplicación tradicional
| Aplicación (web, escritorio) | Videojuego |
|---|---|
| Espera eventos del usuario y responde | Corre continuamente, aunque el usuario no haga nada |
| El tiempo de respuesta importa "poco" (100–300 ms está bien) | Cada frame tiene un presupuesto de milisegundos |
| El estado vive en una base de datos | El estado vive en memoria y cambia 60 veces por segundo |
| Se busca que la tarea sea fácil | Se diseñan obstáculos a propósito |
| La corrección es "que funcione" | Además tiene que **sentirse** bien (game feel) |
| Patrones empresariales, capas, inyección de dependencias | Datos simples, componentes, eventos; la indirección tiene costo |
| Garbage collector rara vez es un problema | Las pausas del GC pueden producir tirones visibles |

**Nota del departamento:** si venís del desarrollo web o de aplicaciones, esta tabla resume los hábitos que vas a tener que ajustar. Tu experiencia en lógica, Git y depuración es una gran ventaja; la arquitectura "empresarial", no tanto.

## Clase 2 — GameObjects, componentes y prefabs

* **GameObject**: contenedor vacío con un **Transform** (posición, rotación, escala)
* **Componente**: comportamiento o dato que se le agrega (Renderer, Collider, Rigidbody, scripts propios)
* **Composición**: un enemigo no "es" un tipo de clase: **tiene** un componente de vida, uno de movimiento y uno de ataque
* **MonoBehaviour**: la clase base de los scripts que se agregan como componentes
* **Jerarquía**: los hijos heredan la transformación del padre
* **Prefab**: un GameObject guardado como asset, que se puede instanciar muchas veces. Las **variantes de prefab** heredan de otro prefab
* **Escenas**: niveles o pantallas
* **Inspector**: `[SerializeField] private` expone un campo privado para ajustarlo sin tocar código (preferible a hacer todo `public`)

```csharp
using UnityEngine;

public class Rotador : MonoBehaviour
{
    [SerializeField] private float gradosPorSegundo = 90f;

    private void Update()
    {
        transform.Rotate(0f, gradosPorSegundo * Time.deltaTime, 0f);
    }
}
```

## Clase 3 — Ciclo de vida y tiempo

### Orden de los métodos más usados
| Método | Cuándo se llama | Uso |
|---|---|---|
| `Awake` | Al crearse el objeto (una vez) | Obtener referencias propias (`GetComponent`) |
| `OnEnable` / `OnDisable` | Al activarse / desactivarse | Suscribirse / desuscribirse de eventos |
| `Start` | Antes del primer `Update` (una vez) | Inicializar usando otros objetos |
| `FixedUpdate` | A intervalos fijos (por defecto 50 por segundo) | **Física** |
| `Update` | Una vez por frame | Input, lógica |
| `LateUpdate` | Después de todos los `Update` | Cámaras que siguen al jugador |
| `OnDestroy` | Al destruirse | Liberar recursos |

### Tiempo
* `Time.deltaTime`: segundos desde el frame anterior. **Todo movimiento se multiplica por deltaTime** para no depender de los fps
* `Time.fixedDeltaTime`: el paso de la física
* `Time.timeScale`: velocidad del tiempo (0 = pausa, 0,5 = cámara lenta). `Time.unscaledDeltaTime` ignora la escala (útil en menús de pausa)

### Corrutinas y `Awaitable`
* **Corrutinas** (`IEnumerator` + `yield return`): esperar sin bloquear (`yield return new WaitForSeconds(1f)`)
* **Unity 6** incorpora `Awaitable` para usar `async/await` integrado con el loop de Unity:
```csharp
[SerializeField] private Renderer visual;

private async Awaitable ParpadearAsync()
{
    for (int i = 0; i < 3; i++)
    {
        visual.enabled = false;
        await Awaitable.WaitForSecondsAsync(0.1f);
        visual.enabled = true;
        await Awaitable.WaitForSecondsAsync(0.1f);
    }
}
```

## Clase 4 — Referencias, búsqueda y organización

### Conseguir referencias (de mejor a peor en general)
1. **Arrastrar en el Inspector** (`[SerializeField]`): explícito y rápido
2. **`GetComponent<T>()`** en `Awake`, guardado en una variable (no llamarlo en cada `Update`)
3. **`TryGetComponent`** cuando el componente puede no estar
4. Búsquedas globales (`FindFirstObjectByType`, `FindObjectsByType`, `GameObject.Find`): lentas y frágiles; evitarlas en `Update`

### Organización del proyecto
```
Assets/
  _Proyecto/          ← todo lo propio, separado de los paquetes externos
    Scripts/
      Jugador/
      Enemigos/
      UI/
    Prefabs/
    Escenas/
    Arte/
    Audio/
    Datos/            ← ScriptableObjects (PR09)
```
* **Assembly Definitions** (`.asmdef`): separan el código en ensamblados; compilan más rápido y obligan a ordenar las dependencias (útil en proyectos medianos o grandes)
* **Paquetes** (*Package Manager*): Input System, Cinemachine, AI Navigation, Netcode, etc.

## Ejemplos resueltos

### Ejemplo resuelto: dónde va cada cosa
| Tarea | Método | Por qué |
|---|---|---|
| Obtener el `Rigidbody` propio | `Awake` | Solo depende del propio objeto |
| Buscar al jugador por referencia | `Start` | Otros objetos ya hicieron su `Awake` |
| Leer el input | `Update` | Corre cada frame: no se pierden pulsaciones |
| Aplicar fuerzas | `FixedUpdate` | Sincronizado con el paso de la física |
| Mover la cámara | `LateUpdate` | El jugador ya se movió en este frame |

### Ejemplo en un juego
* Un temporizador de bomba de 10 s implementado con `Time.deltaTime` explota a los 10 s en cualquier computadora; uno que resta 1 por frame explota a los 10 s solo a... 1 fps

### Contraejemplo
```csharp
void Update() { var jugador = GameObject.Find("Jugador"); /* ... */ }
```
Recorre la escena cada frame. Correcto: una referencia asignada en el Inspector o buscada una vez en `Start`.

## Errores frecuentes
* Mover cosas sin `Time.deltaTime`
* Física en `Update` en lugar de `FixedUpdate`
* `GetComponent` o `Find` dentro de `Update`
* Hacer todo `public` en lugar de `[SerializeField] private`
* Un solo script gigante (`GameManager` de 2.000 líneas)
* Suscribirse a eventos en `Start` y nunca desuscribirse

## Actividades prácticas
* [Ejercicios de PR06](../ejercicios/consignas/pr06/README.md) · [Resoluciones](../ejercicios/resultados/pr06/README.md)

## Criterios de evaluación
* Comprensión del game loop y del ciclo de vida
* Uso correcto de componentes y prefabs
* Movimiento independiente del framerate
* Proyecto organizado

## Bibliografía y material complementario
* [Unity Learn](https://learn.unity.com/) — caminos *Unity Essentials* y *Junior Programmer*
* [Unity Manual — Order of execution for event functions](https://docs.unity3d.com/Manual/execution-order.html)
* [Unity Manual — Awaitable](https://docs.unity3d.com/Manual/async-await-support.html)
* Nystrom, R. — *Game Programming Patterns*, capítulos *Game Loop* y *Update Method* ([gratis en línea](https://gameprogrammingpatterns.com/))

## Autoevaluación
1. ¿Qué es un game loop y en qué se diferencia del funcionamiento de una aplicación web?
2. ¿Qué diferencia hay entre `Awake` y `Start`?
3. ¿Por qué la física va en `FixedUpdate`?
4. ¿Qué pasa con un movimiento que no usa `Time.deltaTime` cuando el juego corre a 30 y a 144 fps?
5. ¿Por qué no conviene usar `GameObject.Find` en `Update`?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Un ciclo que se repite muchas veces por segundo (leer input, actualizar, dibujar) haga algo el usuario o no. Una aplicación web espera eventos (un clic, una respuesta) y solo entonces hace algo.
2. `Awake` se llama al crear el objeto (aunque el componente esté desactivado) y sirve para prepararse a sí mismo; `Start` se llama justo antes del primer `Update` con el componente activo, cuando los demás ya hicieron su `Awake`, y sirve para conectarse con otros.
3. Porque la física avanza en pasos fijos para ser estable y predecible; `FixedUpdate` corre sincronizado con esos pasos, sin importar los fps.
4. Se mueve 4,8 veces más a 144 fps que a 30, porque avanza una cantidad fija **por frame**. Con `deltaTime`, avanza lo mismo por segundo.
5. Porque recorre todos los objetos de la escena comparando nombres en cada frame: es lento, se rompe si alguien cambia el nombre y genera dependencia oculta.

</details>
