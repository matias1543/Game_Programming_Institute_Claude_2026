# Resolución — Ejercicio 1: Guardia con percepción

[Ver consigna](../../../consignas/pr11/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Percepción (pseudocódigo):**
```
puedeVer(jugador):
    hacia = jugador - ojos
    si |hacia| > distanciaVision: falso
    si dot(adelante, normalizar(hacia)) < cos(angulo/2): falso
    si Raycast(ojos, hacia, |hacia|, paredes) choca algo: falso
    verdadero
```
**Estados:** Patrulla → (ve) → Persecución → (pierde de vista) → BuscarUltimaPosicion → (llega y no ve nada durante N s) → Patrulla.

**Gizmos:** cono con `Gizmos.DrawLine` en los dos bordes, esfera en la última posición conocida, etiqueta del estado con `Handles.Label` (solo en el editor).

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using UnityEngine;
using UnityEngine.AI;

public class Guardia : MonoBehaviour
{
    private enum Estado { Patrulla, Persecucion, Busqueda }

    [SerializeField] private Transform[] puntos;
    [SerializeField] private Transform jugador;
    [SerializeField] private Transform ojos;
    [SerializeField] private float distanciaVision = 10f;
    [SerializeField, Range(10f, 180f)] private float anguloVision = 90f;
    [SerializeField] private LayerMask obstaculos;

    private NavMeshAgent agente;
    private Estado estado;
    private int indice;
    private Vector3 ultimaPosicion;

    private void Awake() => agente = GetComponent<NavMeshAgent>();

    private void Update()
    {
        bool ve = PuedeVer();
        if (ve) { ultimaPosicion = jugador.position; estado = Estado.Persecucion; }

        switch (estado)
        {
            case Estado.Patrulla:
                if (!agente.pathPending && agente.remainingDistance < 0.3f)
                {
                    indice = (indice + 1) % puntos.Length;
                    agente.SetDestination(puntos[indice].position);
                }
                break;
            case Estado.Persecucion:
                agente.SetDestination(ultimaPosicion);
                if (!ve) estado = Estado.Busqueda;
                break;
            case Estado.Busqueda:
                if (!agente.pathPending && agente.remainingDistance < 0.3f)
                {
                    estado = Estado.Patrulla;
                    agente.SetDestination(puntos[indice].position);
                }
                break;
        }
    }

    private bool PuedeVer()
    {
        Vector3 hacia = jugador.position - ojos.position;
        if (hacia.sqrMagnitude > distanciaVision * distanciaVision) return false;
        if (Vector3.Dot(ojos.forward, hacia.normalized) < Mathf.Cos(anguloVision * 0.5f * Mathf.Deg2Rad)) return false;
        return !Physics.Raycast(ojos.position, hacia.normalized, hacia.magnitude, obstaculos);   // línea de visión
    }

    private void OnDrawGizmos()
    {
        if (ojos == null) return;
        Gizmos.color = estado == Estado.Persecucion ? Color.red : estado == Estado.Busqueda ? Color.yellow : Color.green;
        Vector3 izq = Quaternion.Euler(0f, -anguloVision / 2f, 0f) * ojos.forward * distanciaVision;
        Vector3 der = Quaternion.Euler(0f, anguloVision / 2f, 0f) * ojos.forward * distanciaVision;
        Gizmos.DrawRay(ojos.position, izq);
        Gizmos.DrawRay(ojos.position, der);
        if (estado != Estado.Patrulla) Gizmos.DrawWireSphere(ultimaPosicion, 0.4f);
    }
}
```

</details>

## Cómo se llega

1. Implementá la percepción y dibujala con Gizmos
2. Agregá la patrulla
3. Agregá persecución y búsqueda
4. Probá esconderte detrás de una pared

## Errores frecuentes

* Ver a través de paredes (falta el raycast)
* Perseguir la posición actual en lugar de la última conocida
* No volver a patrullar

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Patrulla entre puntos | 2 |
| Visión con distancia, cono y línea de visión | 3 |
| Persecución y búsqueda de la última posición | 3 |
| Gizmos de cono, estado y posición | 2 |
