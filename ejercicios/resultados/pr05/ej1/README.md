# Resolución — Ejercicio 1: Vectores

[Ver consigna](../../../consignas/pr05/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

Valores verificados con [`verificacion.py`](../verificacion.py):
1. B − A = **(6, 8)**; distancia = √(36 + 64) = **10**; dirección = **(0,6; 0,8)**
2. |(1, 1)| = √2 ≈ **1,414** → **41,4 %** más rápido. Normalizado: (0,707; 0,707)
3. A 60 fps: 5 · (1/60) ≈ **0,083 u por frame**; a 30 fps: **0,167 u por frame**. En un segundo, **5 u en ambos casos** (por eso se multiplica por `deltaTime`)

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using System.Numerics;

var a = new Vector2(2, 3);
var b = new Vector2(8, 11);
Vector2 ab = b - a;
Console.WriteLine($"Vector AB: {ab}, distancia: {ab.Length()}, dirección: {Vector2.Normalize(ab)}");
// <6, 8>, 10, <0.6, 0.8>

var diagonal = new Vector2(1, 1);
Console.WriteLine($"Magnitud diagonal: {diagonal.Length():F3} -> {((diagonal.Length() - 1) * 100):F1} % más rápido");
// 1.414 -> 41.4 %

float velocidad = 5f;
foreach (int fps in new[] { 60, 30 })
{
    float porFrame = velocidad * (1f / fps);
    Console.WriteLine($"{fps} fps: {porFrame:F3} u por frame, {porFrame * fps:F1} u por segundo");
}
```

</details>

## Cómo se llega

1. Hacé las cuentas en papel primero
2. Vector de A a B = B − A
3. Distancia = magnitud; dirección = vector / magnitud
4. Para el movimiento: velocidad × tiempo de un frame

## Errores frecuentes

* Calcular A − B (el vector al revés)
* Olvidar normalizar el input diagonal
* Pensar que a 30 fps se recorre la mitad en un segundo

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Vector, distancia y dirección correctos | 4 |
| Diagonal sin normalizar | 3 |
| Movimiento por frame y por segundo | 3 |
