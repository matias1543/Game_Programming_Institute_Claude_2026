# Resolución — Ejercicio 2: Capas y triggers

[Ver consigna](../../../consignas/pr07/ej2.md)

**Matriz esperada (✓ = colisionan):**

| | Jugador | Enemigo | ProyJugador | ProyEnemigo | Escenario |
|---|---|---|---|---|---|
| **Jugador** | — | ✓ | ✗ | ✓ | ✓ |
| **Enemigo** | | ✗ | ✓ | ✗ | ✓ |
| **ProyJugador** | | | ✗ | ✗ | ✓ |
| **ProyEnemigo** | | | | ✗ | ✓ |

* La zona trigger en una capa propia (o con la máscara configurada) que solo colisione con Jugador
