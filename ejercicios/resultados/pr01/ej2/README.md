# Resolución — Ejercicio 2: Calculadora de daño

[Ver consigna](../../../consignas/pr01/ej2.md)

**Pseudocódigo:**
```
función CalcularDanio(ataque, defensa, esCritico):
    danio = max(ataque - defensa, 1)
    si esCritico: danio = danio * 2
    devolver danio
```
**Casos de prueba sugeridos:** (10, 3, no) → 7 · (10, 3, sí) → 14 · (3, 10, no) → 1 · (3, 10, sí) → 2 · (0, 0, no) → 1 · (10, 10, no) → 1

**Decisión a justificar:** ¿el crítico se aplica antes o después del mínimo? (cambia el resultado cuando la defensa es mayor que el ataque).
