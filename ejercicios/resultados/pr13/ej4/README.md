# Resolución — Ejercicio 4: Costo

[Ver consigna](../../../consignas/pr13/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Método:** build de desarrollo, escena con 50 objetos, medir tiempo de frame (GPU) con y sin el efecto. Mejoras típicas: menos muestreos de textura, ruido precalculado en una textura en lugar de calculado, reducir transparencias, LOD del efecto a distancia.

### Respuesta de referencia

**Ejemplo de informe (disolución en 50 enemigos):**

| Medición (build de desarrollo, 1080p) | Tiempo de GPU por frame |
|---|---|
| 50 enemigos sin el efecto | 4,1 ms |
| 50 enemigos con disolución (ruido calculado en el shader) | 6,3 ms |
| 50 enemigos con disolución (ruido en una textura de 256×256) | 4,6 ms |

**Mejora aplicada:** el nodo `Simple Noise` calcula el ruido en cada píxel con varias operaciones; reemplazarlo por un `Sample Texture 2D` de una textura de ruido ya generada cuesta un solo muestreo. **Costo del efecto:** de 2,2 ms a 0,5 ms (los valores son de ejemplo: lo importante es medir antes y después en tu máquina con el mismo escenario).

## Cómo se llega

1. Armá la escena de prueba con 50 objetos
2. Medí con y sin el efecto en un build
3. Identificá la parte más cara
4. Aplicá la mejora y medí de nuevo

## Errores frecuentes

* Medir en el editor
* Proponer mejoras sin medir
* Cambiar varias cosas a la vez

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Medición en build con y sin el efecto | 4 |
| Mejora aplicada | 3 |
| Medición después de la mejora | 2 |
| Conclusión | 1 |
