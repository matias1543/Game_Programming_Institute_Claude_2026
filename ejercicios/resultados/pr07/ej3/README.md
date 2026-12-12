# Resolución — Ejercicio 3: Raycasts

[Ver consigna](../../../consignas/pr07/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Fragmento (detección de piso):**
```csharp
[SerializeField] private LayerMask capaPiso;
[SerializeField] private float distancia = 0.1f;

private bool EnElPiso()
{
    Vector3 origen = transform.position + Vector3.up * 0.05f;   // apenas arriba de los pies
    return Physics.Raycast(origen, Vector3.down, distancia + 0.05f, capaPiso);
}
```
* **Láser**: `Physics.Raycast(origen, dir, out var hit, alcance, mascara)` → dibujar hasta `hit.point` o hasta el alcance
* **Sin basura**: `Physics.RaycastNonAlloc` con un arreglo reutilizado (para consultas que devuelven varios resultados)

**Error típico:** el rayo empieza **dentro** del propio collider y lo detecta: empezar fuera o excluir la capa propia.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using UnityEngine;

public class Rayos : MonoBehaviour
{
    [SerializeField] private LayerMask capaPiso;
    [SerializeField] private LayerMask capaLaser;          // escenario + enemigos, sin el jugador
    [SerializeField] private float alcance = 30f;
    [SerializeField] private int danioHitscan = 10;

    private readonly RaycastHit[] buffer = new RaycastHit[8];

    public bool EnElPiso()
    {
        Vector3 origen = transform.position + Vector3.up * 0.05f;
        return Physics.Raycast(origen, Vector3.down, 0.15f, capaPiso);
    }

    private void Update()
    {
        // Láser: se corta en la primera pared
        Vector3 o = transform.position + Vector3.up;
        Vector3 d = transform.forward;
        float largo = Physics.Raycast(o, d, out RaycastHit hit, alcance, capaLaser) ? hit.distance : alcance;
        Debug.DrawRay(o, d * largo, Color.red);
    }

    public void DispararHitscan()
    {
        Vector3 o = transform.position + Vector3.up;
        int n = Physics.RaycastNonAlloc(o, transform.forward, buffer, alcance, capaLaser);
        // RaycastNonAlloc no ordena: buscar el impacto más cercano
        int masCercano = -1;
        for (int i = 0; i < n; i++)
            if (masCercano < 0 || buffer[i].distance < buffer[masCercano].distance) masCercano = i;

        if (masCercano >= 0 && buffer[masCercano].collider.TryGetComponent(out Vida vida))
            vida.RecibirDanio(danioHitscan);   // si lo primero es una pared, no daña a nadie
    }
}
```

</details>

## Cómo se llega

1. Empezá por la detección de piso y dibujá el rayo
2. Hacé el láser con `out RaycastHit`
3. Para el hitscan, usá el primer impacto y verificá si tiene vida
4. Agregá máscaras y la versión con buffer

## Errores frecuentes

* Empezar el rayo dentro del propio collider
* Asumir que `RaycastNonAlloc` devuelve ordenado
* Dañar a través de paredes

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Detección de piso | 3 |
| Láser cortado en la primera pared con DrawRay | 2 |
| Hitscan al primero en la línea | 3 |
| Máscaras de capa y versión sin basura | 2 |
