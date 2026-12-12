# Resolución — Ejercicio 5: Mapa en grilla

[Ver consigna](../../../consignas/pr01/ej5.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Guía:**
1. `char[,] mapa = new char[10, 10];` cargado desde un arreglo de `string`
2. Guardar la posición del jugador en dos `int` (no buscarla cada vez)
3. Leer la tecla con `Console.ReadKey(true).Key`
4. Calcular la posición **destino**; si es `#`, no moverse
5. Si es `$`, sumar y reemplazar por `.`
6. Redibujar con `Console.Clear()` (o `Console.SetCursorPosition(0, 0)` para evitar parpadeo)

**Errores típicos:** confundir `[fila, columna]` con `[x, y]`; salirse del arreglo en los bordes.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
string[] filas =
{
    "##########",
    "#@...#..$#",
    "#.##.#.#.#",
    "#..#...#.#",
    "##.###.#.#",
    "#....$...#",
    "#.######.#",
    "#$.....#.#",
    "#....#...#",
    "##########",
};

char[,] mapa = new char[10, 10];
int filaJugador = 0, colJugador = 0, tesorosRestantes = 0;
for (int f = 0; f < 10; f++)
    for (int c = 0; c < 10; c++)
    {
        mapa[f, c] = filas[f][c];
        if (mapa[f, c] == '@') { filaJugador = f; colJugador = c; }
        if (mapa[f, c] == '$') tesorosRestantes++;
    }

Console.CursorVisible = false;
while (tesorosRestantes > 0)
{
    Dibujar();
    var tecla = Console.ReadKey(true).Key;
    int df = 0, dc = 0;
    if (tecla == ConsoleKey.W) df = -1;
    else if (tecla == ConsoleKey.S) df = 1;
    else if (tecla == ConsoleKey.A) dc = -1;
    else if (tecla == ConsoleKey.D) dc = 1;
    else continue;

    int nf = filaJugador + df, nc = colJugador + dc;
    if (nf < 0 || nf >= 10 || nc < 0 || nc >= 10 || mapa[nf, nc] == '#') continue;
    if (mapa[nf, nc] == '$') tesorosRestantes--;
    mapa[filaJugador, colJugador] = '.';
    mapa[nf, nc] = '@';
    filaJugador = nf;
    colJugador = nc;
}
Dibujar();
Console.WriteLine("\n¡Juntaste todos los tesoros!");

void Dibujar()
{
    Console.SetCursorPosition(0, 0); // evita el parpadeo de Console.Clear()
    for (int f = 0; f < 10; f++)
    {
        for (int c = 0; c < 10; c++) Console.Write(mapa[f, c]);
        Console.WriteLine();
    }
    Console.WriteLine($"Tesoros restantes: {tesorosRestantes} ");
}
```

</details>

## Cómo se llega

1. Cargá el mapa desde un arreglo de `string` para poder dibujarlo a mano
2. Guardá la posición del jugador en variables
3. Calculá la celda destino y verificá bordes y paredes antes de moverte
4. Contá los tesoros al cargar y restá al recoger

## Errores frecuentes

* Confundir fila con columna (`[y, x]` vs. `[x, y]`)
* Salirse del arreglo en los bordes
* Parpadeo por usar `Console.Clear()` cada frame

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Mapa cargado y dibujado | 2 |
| Movimiento con WASD sin atravesar paredes | 3 |
| Tesoros y victoria | 3 |
| Sin salirse del arreglo y sin parpadeo | 2 |
