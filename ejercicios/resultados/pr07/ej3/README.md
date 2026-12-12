# Resolución — Ejercicio 3: Raycasts

[Ver consigna](../../../consignas/pr07/ej3.md)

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
