# Resolución — Ejercicio 3: Efecto a elección

[Ver consigna](../../../consignas/pr13/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Criterios:** el documento explica **qué hace cada grupo de nodos** (por ejemplo, "el Fresnel da un valor alto en los bordes porque la normal es casi perpendicular a la dirección de la cámara") y no solo los enumera.

### Respuesta de referencia

**Ejemplo de documentación (escudo con fresnel):**

| Grupo de nodos | Qué hace | Por qué funciona |
|---|---|---|
| `Fresnel Effect` (Power = 3) | Da 1 en los bordes y 0 en el centro | En los bordes, la normal de la superficie es casi perpendicular a la dirección en que mira la cámara |
| `Multiply` con color HDR | Pinta el borde con brillo | Un color HDR (intensidad > 1) activa el bloom del posprocesado |
| `Sample Texture 2D` (hexágonos) + `Tiling And Offset` animado con `Time` | Patrón que se desplaza | Sumar el tiempo al offset mueve la textura sin animar la malla |
| `Add` del fresnel + hexágonos × 0,3 → *Alpha* | Transparente en el centro, visible en los bordes | El escudo no tapa al personaje pero se lee su silueta |
| *Surface* = Transparent, *Blend* = Additive | Suma luz sobre lo que hay detrás | Un escudo de energía emite luz, no la bloquea |

## Cómo se llega

1. Elegí el efecto y buscá una referencia visual
2. Armá el grafo por grupos
3. Para cada grupo, escribí qué hace y por qué
4. Ajustá valores y mostrá el resultado

## Errores frecuentes

* Enumerar nodos sin explicar
* Copiar un grafo sin entenderlo
* No mostrar el resultado

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Efecto funcionando | 3 |
| Cada grupo de nodos explicado | 4 |
| El porqué de cada grupo, no solo el qué | 3 |
