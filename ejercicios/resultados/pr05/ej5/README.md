# Resolución — Ejercicio 5: Lerp y framerate

[Ver consigna](../../../consignas/pr05/ej5.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

Valores verificados con [`verificacion.py`](../verificacion.py):

| fps | `Lerp(x, 10, 0.1)` por frame | Con `1 − exp(−k·dt)`, k ≈ 6,322 |
|---|---|---|
| 30 | 9,576 | 9,982 |
| 60 | 9,982 | 9,982 |
| 144 | 10,000 | 9,982 |

* k = −60 · ln(0,9) ≈ **6,322**
* **Conclusión:** una cámara con `Lerp` constante sigue más lento en computadoras lentas y "pegada" en las rápidas. Con el suavizado exponencial se comporta igual a cualquier framerate

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
float SimularLerp(int fps, float t = 0.1f)
{
    float x = 0f;
    for (int i = 0; i < fps; i++) x = x + (10f - x) * t;   // Lerp(x, 10, 0.1)
    return x;
}

float SimularExponencial(int fps, float k)
{
    float x = 0f, dt = 1f / fps;
    for (int i = 0; i < fps; i++) x = x + (10f - x) * (1f - MathF.Exp(-k * dt));
    return x;
}

float k = -60f * MathF.Log(0.9f);      // ≈ 6.322
foreach (int fps in new[] { 30, 60, 144 })
    Console.WriteLine($"{fps,3} fps: Lerp = {SimularLerp(fps):F3} | exponencial = {SimularExponencial(fps, k):F3}");
// 30: 9.576 | 9.982   60: 9.982 | 9.982   144: 10.000 | 9.982
```

</details>

**Para la cámara en Unity:**
```csharp
transform.position = Vector3.Lerp(transform.position, objetivo, 1f - Mathf.Exp(-suavidad * Time.deltaTime));
```

## Cómo se llega

1. Simulá el bucle: tantos pasos como fps
2. Compará los tres resultados
3. Despejá k de 1 − exp(−k/60) = 0,1
4. Repetí la simulación con la fórmula nueva

## Errores frecuentes

* Simular sin respetar la cantidad de frames por segundo
* Usar `Lerp` con `t = velocidad * deltaTime` creyendo que es independiente
* No sacar la conclusión para la cámara

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Simulación con Lerp a 3 framerates | 3 |
| k calculado | 3 |
| Verificación de independencia del framerate | 2 |
| Conclusión para la cámara | 2 |
