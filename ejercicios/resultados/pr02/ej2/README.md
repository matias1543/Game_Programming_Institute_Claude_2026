# Resolución — Ejercicio 2: Herencia vs. composición

[Ver consigna](../../../consignas/pr02/ej2.md)

**Herencia:** `Enemigo → Volador → Murcielago`, `Enemigo → Caminante → Esqueleto`... el **fantasma** vuela **y** dispara **y** atraviesa paredes: no entra en ninguna rama sin duplicar código. La torreta "dispara" pero no se mueve.

**Composición:** el enemigo tiene una lista de comportamientos: `IMovimiento` (Vuelo, Caminata, Ninguno), `IAtaque` (Mordida, Disparo), `IColision` (Normal, Atraviesa). El fantasma = Vuelo + Disparo + Atraviesa.

**Elección:** composición, porque las combinaciones crecen y se arman sin clases nuevas. Es el modelo que usa Unity.
