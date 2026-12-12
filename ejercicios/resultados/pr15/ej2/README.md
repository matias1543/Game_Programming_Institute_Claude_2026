# Resolución — Ejercicio 2: Escena de estrés

[Ver consigna](../../../consignas/pr15/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Diagnóstico esperado:** buscar al más cercano entre 2.000 objetos, cada uno, cada frame = 2.000 × 2.000 = **4.000.000** de comparaciones por frame (O(n²)).

**Partición espacial (pseudocódigo):**
```
cada frame:
    vaciar celdas
    para cada objeto: celda = (floor(x / tam), floor(y / tam)); agregarlo a esa celda
    para cada objeto:
        buscar solo en su celda y las 8 vecinas (ampliar el radio si no encuentra)
```
Con objetos repartidos de forma pareja, cada búsqueda revisa unos pocos objetos → cerca de O(n). **Medir antes y después** y reportar el tiempo de frame de ambos.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using System.Collections.Generic;
using UnityEngine;

public class GrillaEspacial
{
    private readonly float tamanio;
    private readonly Dictionary<Vector2Int, List<Transform>> celdas = new();

    public GrillaEspacial(float tamanioCelda) => tamanio = tamanioCelda;

    private Vector2Int Celda(Vector3 p) => new(Mathf.FloorToInt(p.x / tamanio), Mathf.FloorToInt(p.z / tamanio));

    public void Reconstruir(List<Transform> objetos)
    {
        foreach (var lista in celdas.Values) lista.Clear();     // reutilizar listas: sin basura
        foreach (var t in objetos)
        {
            var c = Celda(t.position);
            if (!celdas.TryGetValue(c, out var lista)) celdas[c] = lista = new List<Transform>();
            lista.Add(t);
        }
    }

    public Transform MasCercano(Transform origen, int radioCeldas = 1)
    {
        var c = Celda(origen.position);
        Transform mejor = null;
        float mejorD2 = float.MaxValue;
        for (int dx = -radioCeldas; dx <= radioCeldas; dx++)
            for (int dz = -radioCeldas; dz <= radioCeldas; dz++)
            {
                if (!celdas.TryGetValue(new Vector2Int(c.x + dx, c.y + dz), out var lista)) continue;
                foreach (var t in lista)
                {
                    if (t == origen) continue;
                    float d2 = (t.position - origen.position).sqrMagnitude;   // sin raíz cuadrada
                    if (d2 < mejorD2) { mejorD2 = d2; mejor = t; }
                }
            }
        return mejor;      // null si no hay nadie en las celdas vecinas: ampliar el radio si hace falta
    }
}
```

</details>

**Comparación de ejemplo:**

| Versión | Comparaciones por frame | Tiempo del script |
|---|---|---|
| Todos contra todos | 2.000 × 2.000 = 4.000.000 | ≈ 40 ms |
| Grilla (≈ 10 objetos por celda, 9 celdas) | 2.000 × 90 ≈ 180.000 | ≈ 2,5 ms |

Los tiempos dependen de la máquina; la reducción de comparaciones (≈ 22 veces menos) no.

## Cómo se llega

1. Medí la versión simple
2. Calculá cuántas comparaciones hace
3. Implementá la grilla
4. Medí de nuevo con la misma escena

## Errores frecuentes

* Celdas demasiado chicas o grandes
* Crear listas nuevas cada frame
* No buscar en las celdas vecinas

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Medición inicial | 2 |
| Diagnóstico O(n²) | 2 |
| Partición espacial correcta | 4 |
| Comparación antes y después | 2 |
