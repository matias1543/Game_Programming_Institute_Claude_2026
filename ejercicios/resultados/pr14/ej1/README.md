# Resolución — Ejercicio 1: Atributos y gizmos

[Ver consigna](../../../consignas/pr14/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Criterios:** los valores tienen rangos que evitan configuraciones inválidas; los tooltips explican la unidad ("segundos", "unidades por segundo"); los gizmos muestran lo que un diseñador necesita ver. El registro de la prueba con otra persona es la parte más importante.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using UnityEngine;

public class EnemigoPatrulla : MonoBehaviour
{
    [Header("Movimiento")]
    [Tooltip("Velocidad en unidades por segundo")]
    [SerializeField, Range(0.5f, 10f)] private float velocidad = 3f;

    [Tooltip("Tiempo de espera en cada punto, en segundos")]
    [SerializeField, Min(0f)] private float espera = 1f;

    [SerializeField] private Transform[] puntos;

    [Header("Percepción")]
    [Tooltip("Distancia a la que ve al jugador, en unidades")]
    [SerializeField, Range(1f, 30f)] private float radioVision = 8f;

    [Tooltip("Ángulo total del cono de visión, en grados")]
    [SerializeField, Range(10f, 360f)] private float anguloVision = 90f;

    private void OnDrawGizmosSelected()
    {
        Gizmos.color = new Color(1f, 0.8f, 0f, 0.6f);
        Gizmos.DrawWireSphere(transform.position, radioVision);

        Vector3 izq = Quaternion.Euler(0f, -anguloVision / 2f, 0f) * transform.forward * radioVision;
        Vector3 der = Quaternion.Euler(0f, anguloVision / 2f, 0f) * transform.forward * radioVision;
        Gizmos.DrawLine(transform.position, transform.position + izq);
        Gizmos.DrawLine(transform.position, transform.position + der);

        if (puntos == null) return;
        Gizmos.color = Color.cyan;
        for (int i = 0; i < puntos.Length; i++)
        {
            if (puntos[i] == null) continue;
            Gizmos.DrawSphere(puntos[i].position, 0.2f);
            Transform siguiente = puntos[(i + 1) % puntos.Length];
            if (siguiente != null) Gizmos.DrawLine(puntos[i].position, siguiente.position);
        }
    }
}
```

</details>

**Registro de la prueba (ejemplo):**

| Qué intentó | Qué le costó | Mejora aplicada |
|---|---|---|
| Hacer que el enemigo vea más lejos | Encontró `radioVision` rápido gracias al círculo | Ninguna |
| Que espere más en cada punto | No sabía si `espera` era en segundos o frames | Tooltip con la unidad |
| Agregar un punto de patrulla | Arrastró un objeto con otra escala y el camino se veía raro | Gizmo con el recorrido entre puntos |

## Cómo se llega

1. Revisá cada valor expuesto y decidí su rango y unidad
2. Agregá atributos y tooltips
3. Agregá gizmos para radios y caminos
4. Hacé la prueba con otra persona sin ayudarla

## Errores frecuentes

* Tooltips que repiten el nombre
* Rangos que impiden valores útiles
* Ayudar durante la prueba

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Atributos con rangos y unidades | 3 |
| Gizmos útiles | 3 |
| Prueba con otra persona registrada | 3 |
| Mejoras a partir de la prueba | 1 |
