# Resolución — Ejercicio 3: BFS en grilla

[Ver consigna](../../../consignas/pr03/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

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

### Respuesta de referencia

La implementación completa ya está en la sección anterior y está verificada con el script `grillas.py`: **19 pasos**, **51 celdas visitadas**. Para el caso sin camino, encerrá la G con dos paredes: la fila 8 pasa a `......#.#G` y la fila 9 a `####.....#` y verificá que el programa informe "no hay camino" sin errores.

## Cómo se llega

1. Resolvé un mapa de 4×4 en papel con BFS
2. Programá BFS con una cola y un diccionario "vino de"
3. Reconstruí el camino desde la meta hacia atrás
4. Probá el caso sin camino

## Errores frecuentes

* Marcar como visitado al **sacar** de la cola (se agrega varias veces)
* Confundir x con y al leer el mapa
* No manejar el caso sin camino

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| BFS correcto (19 pasos) | 4 |
| Camino dibujado | 2 |
| Celdas visitadas informadas | 2 |
| Caso sin camino | 2 |
