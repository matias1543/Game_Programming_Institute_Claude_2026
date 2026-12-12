# Resolución — Ejercicio 3: Trigonometría

[Ver consigna](../../../consignas/pr05/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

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

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using UnityEngine;

public class GizmosTrigonometria : MonoBehaviour
{
    [SerializeField] private Vector3 objetivoTorreta = new(-3f, 0f, 3f);
    [SerializeField, Range(1, 15)] private int balas = 5;
    [SerializeField, Range(0f, 180f)] private float abanico = 60f;
    [SerializeField] private float radioOrbita = 2f;
    [SerializeField] private float gradosPorSegundo = 90f;

    private void OnDrawGizmos()
    {
        Vector3 o = transform.position;

        // 1. Torreta: Atan2 da el ángulo correcto en los 4 cuadrantes
        Vector3 hacia = objetivoTorreta - o;
        float angulo = Mathf.Atan2(hacia.z, hacia.x) * Mathf.Rad2Deg;   // 135° para (-3, 3)
        Gizmos.color = Color.red;
        Gizmos.DrawLine(o, objetivoTorreta);
        Gizmos.DrawWireSphere(objetivoTorreta, 0.2f);

        // 2. Abanico centrado en la dirección forward
        Gizmos.color = Color.yellow;
        for (int i = 0; i < balas; i++)
        {
            float a = balas == 1 ? 0f : -abanico / 2f + i * abanico / (balas - 1);
            Vector3 dir = transform.rotation * Quaternion.Euler(0f, a, 0f) * Vector3.forward;
            Gizmos.DrawRay(o, dir * 3f);
        }

        // 3. Órbita: posición según el tiempo
        float t = Application.isPlaying ? Time.time : 0f;
        float rad = gradosPorSegundo * t * Mathf.Deg2Rad;
        Vector3 p = o + new Vector3(Mathf.Cos(rad), 0f, Mathf.Sin(rad)) * radioOrbita;
        Gizmos.color = Color.cyan;
        Gizmos.DrawWireSphere(p, 0.15f);
    }
}
```

</details>

## Cómo se llega

1. Usá `Atan2(y, x)` y no `Atan(y / x)`
2. Para el abanico: paso = ángulo total / (cantidad − 1)
3. Para la órbita: ángulo = velocidad angular × tiempo; posición = (cos, sin) × radio
4. Dibujá cada caso con Gizmos para verlo

## Errores frecuentes

* Mezclar grados y radianes
* Dividir por cero con una sola bala
* Invertir los argumentos de `Atan2`

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Atan2 = 135° explicado | 2 |
| Ángulos del abanico correctos | 3 |
| Órbita en 0, 1 y 2 s | 3 |
| Gizmos en Unity | 2 |
