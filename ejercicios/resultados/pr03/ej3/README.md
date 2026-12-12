# Resolución — Ejercicio 3: BFS en grilla

[Ver consigna](../../../consignas/pr03/ej3.md)

**Resultado esperado** (verificado con [`grillas.py`](../grillas.py)): **19 pasos**, 51 celdas visitadas.
```
S...#.....
*##.#.###.
*#..#...#.
*#.###.#..
*#.....#.#
*####.##..
******#...
.####*#.##
.....*#..G
####.*****
```
(Puede haber otros caminos de 19 pasos según el orden en que se exploran los vecinos.)

**Guía:** ver el pseudocódigo de BFS en la teoría. Decisiones: ¿cómo representás una posición? (`(int x, int y)` como tupla funciona como clave de diccionario) ¿Qué estructura para "ya visitado"? (`Dictionary` de "vino de", que sirve para las dos cosas).
<details>
<summary>Implementación completa (abrir después de intentarlo)</summary>

```csharp
string[] mapa =
{
    "S...#.....",
    ".##.#.###.",
    ".#..#...#.",
    ".#.###.#..",
    ".#.....#.#",
    ".####.##..",
    "......#...",
    ".####.#.##",
    "......#..G",
    "####......",
};

(int x, int y) inicio = Buscar('S'), fin = Buscar('G');
var vinoDe = new Dictionary<(int x, int y), (int x, int y)?> { [inicio] = null };
var cola = new Queue<(int x, int y)>();
cola.Enqueue(inicio);
(int dx, int dy)[] direcciones = { (1, 0), (-1, 0), (0, 1), (0, -1) };

while (cola.Count > 0)
{
    var actual = cola.Dequeue();
    if (actual == fin) break;
    foreach (var (dx, dy) in direcciones)
    {
        var v = (x: actual.x + dx, y: actual.y + dy);
        bool dentro = v.y >= 0 && v.y < mapa.Length && v.x >= 0 && v.x < mapa[0].Length;
        if (dentro && mapa[v.y][v.x] != '#' && !vinoDe.ContainsKey(v))
        {
            vinoDe[v] = actual;
            cola.Enqueue(v);
        }
    }
}

if (!vinoDe.ContainsKey(fin))
{
    Console.WriteLine("No hay camino.");
    return;
}

var camino = new List<(int x, int y)>();
for ((int x, int y)? p = fin; p != null; p = vinoDe[p.Value]) camino.Add(p.Value);
camino.Reverse();

char[][] dibujo = mapa.Select(f => f.ToCharArray()).ToArray();
foreach (var (x, y) in camino.Skip(1).SkipLast(1)) dibujo[y][x] = '*';
foreach (var fila in dibujo) Console.WriteLine(new string(fila));
Console.WriteLine($"Pasos: {camino.Count - 1}. Celdas visitadas: {vinoDe.Count}");

(int, int) Buscar(char c)
{
    for (int y = 0; y < mapa.Length; y++)
    {
        int x = mapa[y].IndexOf(c);
        if (x >= 0) return (x, y);
    }
    throw new InvalidOperationException($"No se encontró '{c}'");
}
```
*Nota:* "celdas visitadas" acá cuenta las celdas descubiertas (agregadas a `vinoDe`); puede diferir un poco del conteo de la referencia en Python, que cuenta las celdas sacadas de la cola.
</details>
