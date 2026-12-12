# Resolución — Ejercicio 2: Producto punto y cruz

[Ver consigna](../../../consignas/pr05/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

Valores verificados con [`verificacion.py`](../verificacion.py):

| Objetivo | Producto punto | Ángulo | ¿Delante? | ¿En el cono de 90°? | Lado |
|---|---|---|---|---|---|
| (3, 0, 4) | 0,800 | 36,87° | Sí | **Sí** | Derecha |
| (4, 0, −3) | −0,600 | 126,87° | No (detrás) | No | Derecha |
| (−5, 0, 5) | 0,707 | 45,00° | Sí | **No** (justo en el borde: el ángulo no es menor que 45°) | Izquierda |

* **Cono**: comparar el producto punto con cos(45°) ≈ 0,707
* **Lado**: en Unity, `Vector3.Cross(forward, direccion).y > 0` → derecha; `< 0` → izquierda
* **Caso borde**: decidí si el borde cuenta (`>` o `>=`) y documentalo; los errores de punto flotante hacen que justo en el borde el resultado sea impredecible

### Respuesta de referencia

La tabla de la sección anterior es la respuesta completa (verificada con `verificacion.py`). Fragmento para Unity:
```csharp
bool EnElCono(Vector3 objetivo, float anguloTotal)
{
    Vector3 hacia = (objetivo - transform.position).normalized;
    return Vector3.Dot(transform.forward, hacia) > Mathf.Cos(anguloTotal * 0.5f * Mathf.Deg2Rad);
}
bool ALaDerecha(Vector3 objetivo) => Vector3.Cross(transform.forward, objetivo - transform.position).y > 0f;
```

## Cómo se llega

1. Calculá la dirección al objetivo y normalizala
2. Producto punto con el forward: el signo dice delante o detrás
3. Compará con cos(45°) para el cono
4. Producto cruz: el signo de la componente y dice el lado

## Errores frecuentes

* Comparar ángulos en lugar de cosenos (sirve, pero es más caro)
* Olvidar normalizar antes del producto punto
* No decidir qué pasa justo en el borde

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Delante o detrás correcto | 2 |
| Ángulos correctos | 2 |
| Cono con producto punto | 3 |
| Lado con producto cruz | 2 |
| Caso borde discutido | 1 |
