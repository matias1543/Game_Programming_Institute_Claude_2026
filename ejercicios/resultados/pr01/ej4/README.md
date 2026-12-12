# Resolución — Ejercicio 4: Combate por turnos

[Ver consigna](../../../consignas/pr01/ej4.md)

**Pseudocódigo de referencia:**
```
mientras jugador vivo y monstruo vivo:
    mostrar estado
    acción = leer acción válida (atacar / defender / curar si quedan usos)
    resolver acción del jugador
    si monstruo murió: salir
    acción_monstruo = al azar
    resolver acción del monstruo (si el jugador se defendió, daño a la mitad)
    el escudo del jugador se apaga al final del turno
mostrar resultado
```
**Criterios:** el pseudocódigo corresponde al código; las funciones están separadas (`TurnoJugador`, `TurnoMonstruo`, `MostrarEstado`); los usos de curación se respetan.
