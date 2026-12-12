# Resolución — Ejercicio 2: Controlador de plataformas

[Ver consigna](../../../consignas/pr08/ej2.md)

**Guía (sin el sistema completo):**
1. Parámetros: `velocidadMax`, `aceleracion`, `desaceleracion`, `controlAereo`, `alturaSalto`, `tiempoApice`, `multCaida`, `multCorte`, `tiempoCoyote`, `tiempoBuffer`
2. Derivar en `OnValidate`: `gravedad = 2 * altura / (t * t)`, `velInicial = 2 * altura / t`
3. Leer input en `Update`, guardar en variables; aplicar física en `FixedUpdate`
4. Temporizadores de coyote y buffer (ver el pseudocódigo de Game Design GD06, ej2)
5. Rigidbody2D con gravedad 0 y gravedad propia, o movimiento cinemático con raycasts (más control, más trabajo): **elegí y justificá**

**Pseudocódigo del paso de física:**
```
objetivo = input.x * velocidadMax
tasa = (input.x != 0 ? aceleracion : desaceleracion) * (enPiso ? 1 : controlAereo)
vel.x = MoveTowards(vel.x, objetivo, tasa * dt)
g = gravedad * (vel.y < 0 ? multCaida : (!mantieneSalto ? multCorte : 1))
vel.y -= g * dt
```
