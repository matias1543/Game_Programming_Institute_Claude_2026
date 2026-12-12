# Resolución — Ejercicio 1: Game loop en papel

[Ver consigna](../../../consignas/pr06/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Criterios:** el orden es correcto (Awake → OnEnable → Start antes del primer frame; en cada frame: FixedUpdate (0, 1 o varias veces) → Update → LateUpdate → render); la tabla de diferencias usa ejemplos concretos (ver la tabla de la teoría).

### Respuesta de referencia

**Ejemplo de respuesta:**

> Antes del primer frame, Unity llama a `Awake` en cada componente (se preparan las referencias propias), después a `OnEnable` y, justo antes del primer `Update` de ese objeto, a `Start` (se conectan con otros objetos, que ya hicieron su `Awake`).
>
> En cada frame: Unity lee el input. Después corre `FixedUpdate` las veces que haga falta para alcanzar el tiempo real con pasos de 0,02 s: puede ser 0, 1 o varias veces (por ejemplo, a 30 fps suele correr 1 o 2 veces; a 144 fps, en la mayoría de los frames 0). Después de cada paso de física se resuelven las colisiones y los triggers. Luego corre `Update` una vez (la lógica de juego y el input), después las animaciones, después `LateUpdate` (la cámara, que sigue al jugador cuando ya se movió) y por último se dibuja el frame.

| | Aplicación (por ejemplo, una planilla de cálculo) | Videojuego |
|---|---|---|
| Ciclo | Espera eventos: si no tocás nada, no hace nada | Simula continuamente, 60 veces por segundo |
| Tiempo | No importa cuánto tarda en responder, mientras sea poco | Cada frame tiene un presupuesto: 16,6 ms a 60 fps |
| Estado | Cambia solo por acciones del usuario | Cambia solo (enemigos, física, temporizadores) |

## Cómo se llega

1. Abrí la documentación del orden de ejecución de Unity
2. Escribí la secuencia con tus palabras, sin copiar
3. Explicá por qué `FixedUpdate` puede correr 0 o varias veces
4. Elegí una aplicación que uses y compará

## Errores frecuentes

* Poner `Start` antes de `Awake`
* Decir que `FixedUpdate` corre una vez por frame
* Diferencias vagas ("el juego es más rápido")

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Orden de inicialización correcto | 3 |
| FixedUpdate explicado (0, 1 o varias veces) | 3 |
| Update, LateUpdate y render en orden | 2 |
| Tabla con 3 diferencias concretas | 2 |
