# Resolución — Ejercicio 5: Object pool

[Ver consigna](../../../consignas/pr09/ej5.md)

**Resultado esperado en el Profiler:** con `Instantiate`/`Destroy`, asignaciones de memoria en cada disparo y picos periódicos del GC; con el pool, casi 0 bytes asignados por frame después de calentar el pool.

**Detalle:** la bala tiene que **reiniciar** su estado al salir del pool (velocidad, tiempo de vida, trail) y devolverse con `Release` una sola vez (devolverla dos veces lanza una excepción en el pool de Unity con la verificación activada).
