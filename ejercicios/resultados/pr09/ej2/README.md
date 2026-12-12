# Resolución — Ejercicio 2: Máquina de estados

[Ver consigna](../../../consignas/pr09/ej2.md)

**Comparación esperable:**

| | `enum` + `switch` | Patrón State |
|---|---|---|
| Líneas | Menos | Más (una clase por estado) |
| Agregar un estado | Tocar el `switch` | Agregar una clase |
| Legibilidad con 4 estados | Alta | Media |
| Legibilidad con 15 estados | Baja | Alta |

**Para este enemigo (4 estados):** `enum` + `switch` es suficiente. El patrón State se justifica cuando los estados tienen mucha lógica propia o el enemigo crece.
