# Resolución — Ejercicio 6: Depurador

[Ver consigna](../../../consignas/pr01/ej6.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Criterios:**
* Los 3 errores son **lógicos** (el programa compila y corre)
* Para cada uno: dónde se puso el breakpoint, qué variable se inspeccionó, qué valor se esperaba y cuál apareció
* Uso de breakpoints condicionales cuando el error aparece tarde (por ejemplo, `vida < 0`)

### Respuesta de referencia

**Ejemplo de documentación de los 3 errores (sobre el combate del ejercicio 4):**

| # | Error introducido | Síntoma | Breakpoint | Variable inspeccionada | Esperado / obtenido |
|---|---|---|---|---|---|
| 1 | `jugadorDefendiendo = false;` movido **antes** de `TurnoMonstruo()` | Defenderse nunca reduce el daño | Línea `if (jugadorDefendiendo) danio /= 2;` | `jugadorDefendiendo` | `true` / `false` |
| 2 | `curacionesRestantes--` dentro de la condición `if (curacionesRestantes >= 0)` | Se puede curar 4 veces | Breakpoint condicional `curacionesRestantes < 0` en `TurnoJugador` | `curacionesRestantes` | Nunca negativo / llega a −1 |
| 3 | `azar.Next(10, 20)` en lugar de `Next(10, 21)` | El daño máximo nunca es 20 | Después del `Next` | `danio` | Entre 10 y 20 / entre 10 y 19 |

* El error 3 es el más difícil: el programa "funciona". Solo aparece revisando valores en el depurador o con muchas pruebas

## Cómo se llega

1. Elegí errores de distinto tipo: de orden, de límite y de rango
2. Anotá cada error en un archivo aparte (para corregir después)
3. Para encontrarlos: síntoma → breakpoint donde se decide ese comportamiento → inspeccionar
4. Usá un breakpoint condicional cuando el error aparece después de muchos turnos

## Errores frecuentes

* Introducir errores de compilación (no son lógicos)
* Encontrarlos leyendo el código en lugar de usar el depurador
* No documentar el valor esperado y el obtenido

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| 3 errores lógicos (compila y corre) | 3 |
| Proceso documentado para cada uno | 4 |
| Uso de breakpoints condicionales | 2 |
| Conclusión | 1 |
