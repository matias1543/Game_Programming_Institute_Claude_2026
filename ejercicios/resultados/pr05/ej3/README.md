# Resolución — Ejercicio 3: Trigonometría

[Ver consigna](../../../consignas/pr05/ej3.md)

Valores verificados con [`verificacion.py`](../verificacion.py):
1. `Atan2(3, -3)` = **135°** (Atan(3/−3) daría −45°: el cuadrante equivocado)
2. Abanico de 5 balas en 60°: **−30°, −15°, 0°, 15°, 30°** respecto de la dirección del arma (paso = 60 / (5 − 1))
3. Órbita: t = 0 → **(2, 0)** · t = 1 → **(0, 2)** · t = 2 → **(−2, 0)**

**Fragmento para el abanico:**
```csharp
for (int i = 0; i < cantidad; i++)
{
    float angulo = -abanico / 2f + i * abanico / (cantidad - 1);
    Quaternion rot = transform.rotation * Quaternion.Euler(0f, angulo, 0f);
    Disparar(rot * Vector3.forward);
}
```
(Con `cantidad = 1` hay división por cero: contemplarlo.)
