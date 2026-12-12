# Resolución — Ejercicio 1: Medir

[Ver consigna](../../../consignas/pr15/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Criterios:** el informe usa un **build** (no el editor), distingue CPU y GPU, nombra los marcadores concretos y propone hipótesis para cada uno. Ver la [plantilla](../../../../plantillas/informe-profiling.md).

### Respuesta de referencia

**Ejemplo de informe completo:**

| Dato | Valor (build de desarrollo, 1080p) |
|---|---|
| Tiempo de frame promedio | 22 ms (≈ 45 fps; objetivo: 16,6 ms) |
| CPU (hilo principal) / GPU | 20 ms / 9 ms → **limitado por CPU** |
| Memoria asignada por frame (*GC Alloc*) | 3,2 KB |

| Marcador | Tiempo | Hipótesis |
|---|---|---|
| `Enemigo.Update` | 8,5 ms | 300 enemigos llaman a `FindGameObjectsWithTag` cada frame |
| `Physics.Simulate` | 4,0 ms | Todas las capas chocan con todas (matriz sin configurar) |
| `HUD.Update` | 2,1 ms | Concatena textos cada frame aunque no cambien |
| `Animator.Update` | 1,8 ms | Animators activos en enemigos fuera de pantalla |
| `GC.Collect` (picos) | 6 ms cada 3 s | La basura de `HUD.Update` y `FindGameObjectsWithTag` |

## Cómo se llega

1. Hacé un build de desarrollo con *Autoconnect Profiler*
2. Grabá unos segundos de juego típico
3. Mirá primero CPU vs. GPU
4. Ordená los marcadores por tiempo y anotá 5

## Errores frecuentes

* Medir en el editor
* No distinguir CPU y GPU
* Marcadores sin hipótesis

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Build de desarrollo con Profiler conectado | 2 |
| CPU vs. GPU distinguidos | 2 |
| 5 marcadores con hipótesis | 4 |
| Memoria por frame | 2 |
