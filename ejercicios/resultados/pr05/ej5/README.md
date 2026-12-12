# Resolución — Ejercicio 5: Lerp y framerate

[Ver consigna](../../../consignas/pr05/ej5.md)

Valores verificados con [`verificacion.py`](../verificacion.py):

| fps | `Lerp(x, 10, 0.1)` por frame | Con `1 − exp(−k·dt)`, k ≈ 6,322 |
|---|---|---|
| 30 | 9,576 | 9,982 |
| 60 | 9,982 | 9,982 |
| 144 | 10,000 | 9,982 |

* k = −60 · ln(0,9) ≈ **6,322**
* **Conclusión:** una cámara con `Lerp` constante sigue más lento en computadoras lentas y "pegada" en las rápidas. Con el suavizado exponencial se comporta igual a cualquier framerate
