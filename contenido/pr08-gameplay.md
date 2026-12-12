# PR08 — Programación de gameplay: movimiento, cámara e input

> **Departamento:** Programación y Tecnología · **Profesor responsable:** Profesor de Programación de Videojuegos · **Clases:** 4 · **Correlativas:** PR07
>
> **Objetivos de aprendizaje**
> * Leer el input de forma independiente del dispositivo con el Input System
> * Programar movimiento de personajes con buen game feel
> * Programar cámaras que acompañen al jugador
> * Implementar técnicas de feedback (juice) desde el código
>
> **Conocimientos previos:** PR07. Se recomienda cursar Game Design GD06 (game feel) en paralelo

## Clase 1 — Input

* **Input System** (paquete de Unity): separa **acciones** ("Saltar", "Moverse") de **controles** (barra espaciadora, botón A del joystick)
  * Se definen en un asset de acciones (*Input Actions*) con mapas (*Gameplay*, *UI*)
  * Permite **remapear** controles (accesibilidad) y soportar teclado, mouse, joystick y táctil
* Lectura por **polling** (cada frame) o por **eventos** (callbacks al presionar)
```csharp
using UnityEngine;
using UnityEngine.InputSystem;

public class LectorInput : MonoBehaviour
{
    [SerializeField] private InputActionReference mover;
    [SerializeField] private InputActionReference saltar;

    public Vector2 Movimiento { get; private set; }
    public bool SaltoPresionado { get; private set; }

    private void OnEnable()  { mover.action.Enable(); saltar.action.Enable(); }
    private void OnDisable() { mover.action.Disable(); saltar.action.Disable(); }

    private void Update()
    {
        Movimiento = mover.action.ReadValue<Vector2>();
        SaltoPresionado = saltar.action.WasPressedThisFrame();
    }
}
```
* **Separar el input de la lógica**: el componente que mueve al personaje no debería saber si el input viene de un teclado, de una IA o de una repetición grabada

## Clase 2 — Movimiento de personajes

### Decisiones
* ¿Física (Rigidbody) o control directo (CharacterController o movimiento propio)?
* ¿Aceleración y frenado, o respuesta instantánea?
* ¿Cuánto control en el aire?

### Pseudocódigo de un movimiento con aceleración
```
cada paso de física:
    velocidad_objetivo = input.x * velocidad_maxima
    si hay input: tasa = aceleracion
    si no hay input: tasa = desaceleracion
    si está en el aire: tasa *= control_aereo
    velocidad.x = mover_hacia(velocidad.x, velocidad_objetivo, tasa * dt)
```

### Salto con buen game feel
* Altura y tiempo al ápice como parámetros: gravedad = 2·h / t², velocidad inicial = 2·h / t
* Gravedad mayor al caer; corte del salto al soltar el botón
* **Coyote time** e **input buffering** (temporizadores)
* La teoría de diseño está en Game Design GD06; acá se implementa

## Clase 3 — Cámaras

* Cámara en `LateUpdate` (después de que el jugador se movió)
* Técnicas:
  * **Seguimiento suave** con suavizado independiente del framerate (PR05)
  * **Zona muerta** (*dead zone*): la cámara no se mueve mientras el jugador esté dentro de un rectángulo central
  * **Anticipación** (*look ahead*): la cámara se adelanta en la dirección del movimiento
  * **Límites** del nivel
  * **Screen shake** con ruido (Perlin) que decae en el tiempo
* **Cinemachine** (paquete de Unity): cámaras virtuales con seguimiento, zonas muertas, confinamiento, transiciones y shake sin programarlos desde cero. **Usarlo es una decisión válida**; programar la cámara a mano sirve para entender qué hace

## Clase 4 — Feedback y juice desde el código

* **Hit stop**: pausar el tiempo unos milisegundos (`Time.timeScale = 0` y volver con tiempo no escalado)
* **Screen shake**, **flash** (shader o material), **partículas**, **sonido** con variación de pitch
* **Tweens**: animar valores por código (escala, color, posición) con easing. Bibliotecas: DOTween, PrimeTween, LitMotion (de terceros); o corrutinas propias
* **Eventos de juego** que disparan feedback sin acoplar la lógica a los efectos (PR09)
* Siempre con **opciones de accesibilidad** (reducir sacudidas y destellos)

## Errores frecuentes
* Input leído en `FixedUpdate` (se pierden pulsaciones)
* Lógica de movimiento mezclada con lectura de teclas
* Cámara en `Update` (tiembla porque se mueve antes o después del jugador según el orden)
* `Time.timeScale = 0` para el hit stop y olvidarse de restaurarlo
* Parámetros escritos en el código en lugar de expuestos para ajustar

## Actividades prácticas
* [Ejercicios de PR08](../ejercicios/consignas/pr08/README.md) · [Resoluciones](../ejercicios/resultados/pr08/README.md)

## Criterios de evaluación
* Input separado de la lógica y remapeable
* Movimiento con parámetros expuestos y buen game feel
* Cámara estable y configurable
* Feedback proporcional con opciones de accesibilidad

## Bibliografía y material complementario
* [Unity — Input System](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest)
* [Unity — Cinemachine](https://docs.unity3d.com/Packages/com.unity.cinemachine@latest)
* Swink, S. — *Game Feel*
* Pittman, K. — *Math for Game Programmers: Building a Better Jump* (GDC)
* Keren, I. — *Scroll Back: The Theory and Practice of Cameras in Side-Scrollers* (GDC 2015)

## Autoevaluación
1. ¿Qué ventaja tiene separar acciones de controles?
2. ¿Por qué el input no se lee en `FixedUpdate`?
3. ¿Por qué la cámara se actualiza en `LateUpdate`?
4. Describí una zona muerta de cámara y para qué sirve.
5. ¿Qué riesgo tiene implementar el hit stop con `Time.timeScale`?
