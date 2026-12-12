# Resolución — Ejercicio 2: A* en grilla

[Ver consigna](../../../consignas/pr11/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

Resultados verificados con [`grillas.py`](../../pr03/grillas.py):

| Algoritmo | Costo del camino | Pasos | Nodos expandidos |
|---|---|---|---|
| BFS (ignora costos) | **25** | 9 | — |
| Dijkstra (A* sin heurística) | **11** | 11 | 51 |
| A* (Manhattan) | **11** | 11 | **19** |

```
..........
..******..
S**~~~~**G
...~~~~...
...~~~~...
...####...
..........
```
* **BFS** encuentra el camino con menos pasos, pero cruza el pantano (costo 25)
* **Dijkstra** y **A*** encuentran el más barato (costo 11, rodeando por arriba); A* explora **menos de la mitad** de nodos gracias a la heurística
* Manhattan no sobrestima (cada paso cuesta al menos 1), así que A* encuentra el óptimo
<details>
<summary>Implementación completa (abrir después de intentarlo)</summary>

```csharp
string[] mapa =
{
    "..........",
    "..........",
    "S..~~~~..G",
    "...~~~~...",
    "...~~~~...",
    "...####...",
    "..........",
};

var (camino, costo, expandidos) = AEstrella(mapa);
Console.WriteLine(camino == null ? "Sin camino" : $"Costo {costo}, pasos {camino.Count - 1}, expandidos {expandidos}");

static (List<(int x, int y)>? camino, int costo, int expandidos) AEstrella(string[] mapa)
{
    (int x, int y) ini = Buscar(mapa, 'S'), fin = Buscar(mapa, 'G');
    var g = new Dictionary<(int x, int y), int> { [ini] = 0 };
    var vinoDe = new Dictionary<(int x, int y), (int x, int y)>();
    var cerrados = new HashSet<(int x, int y)>();
    var abiertos = new PriorityQueue<(int x, int y), int>();
    abiertos.Enqueue(ini, H(ini, fin));
    int expandidos = 0;

    while (abiertos.TryDequeue(out var actual, out _))
    {
        if (!cerrados.Add(actual)) continue;      // ya expandido con un costo menor
        expandidos++;
        if (actual == fin)
        {
            var camino = new List<(int x, int y)> { actual };
            while (vinoDe.TryGetValue(camino[^1], out var previo)) camino.Add(previo);
            camino.Reverse();
            return (camino, g[fin], expandidos);
        }
        foreach (var (dx, dy) in new[] { (1, 0), (-1, 0), (0, 1), (0, -1) })
        {
            var v = (x: actual.x + dx, y: actual.y + dy);
            if (v.y < 0 || v.y >= mapa.Length || v.x < 0 || v.x >= mapa[0].Length) continue;
            char celda = mapa[v.y][v.x];
            if (celda == '#') continue;
            int nuevoG = g[actual] + (celda == '~' ? 5 : 1);
            if (!g.TryGetValue(v, out int gv) || nuevoG < gv)
            {
                g[v] = nuevoG;
                vinoDe[v] = actual;
                abiertos.Enqueue(v, nuevoG + H(v, fin));
            }
        }
    }
    return (null, 0, expandidos);

    static int H((int x, int y) a, (int x, int y) b) => Math.Abs(a.x - b.x) + Math.Abs(a.y - b.y);
}

static (int x, int y) Buscar(string[] mapa, char c)
{
    for (int y = 0; y < mapa.Length; y++)
    {
        int x = mapa[y].IndexOf(c);
        if (x >= 0) return (x, y);
    }
    throw new InvalidOperationException($"No se encontró '{c}'");
}
```
*`PriorityQueue` no permite actualizar prioridades: se agrega el nodo otra vez y se descartan las entradas viejas con el conjunto `cerrados` (técnica habitual).*
</details>

### Respuesta de referencia

La implementación completa ya está en la sección anterior y los valores están verificados con `grillas.py`: **costo 11** con Dijkstra y con A*, pero A* expande **19 nodos** contra **51** de Dijkstra. BFS encuentra un camino más corto en pasos (9) pero mucho más caro (25), porque atraviesa el pantano.

## Cómo se llega

1. Resolvé un caso chico en papel
2. Implementá Dijkstra con cola de prioridad
3. Agregá la heurística Manhattan
4. Compará costos y nodos expandidos con BFS

## Errores frecuentes

* Heurística que sobreestima (deja de ser óptimo)
* Ignorar el costo del pantano
* No contar nodos expandidos

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| A* con costos y Manhattan | 4 |
| Resultado de costo 11 | 2 |
| Comparación con BFS y Dijkstra | 2 |
| Explicación de por qué la heurística reduce nodos | 2 |
