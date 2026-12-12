# Resolución — Ejercicio 4: Semillas y mezcla

[Ver consigna](../../../consignas/pr03/ej4.md)

**Fisher–Yates:**
```
para i desde n-1 hasta 1:
    j = aleatorio entre 0 e i (inclusive)
    intercambiar elementos i y j
```
**Error frecuente:** elegir `j` entre 0 y n−1 en cada paso: produce mezclas sesgadas.

**Semilla:** `new Random(1234)` genera siempre la misma secuencia → mismas cuevas y mismo mazo. Sirve para **reproducir bugs**, compartir niveles ("semilla del día") y testear.

**Random walk:** empezar en el centro, moverse en una dirección al azar N pasos y "cavar" cada celda visitada.
