# Resolución — Ejercicio 5: Mapa en grilla

[Ver consigna](../../../consignas/pr01/ej5.md)

**Guía:**
1. `char[,] mapa = new char[10, 10];` cargado desde un arreglo de `string`
2. Guardar la posición del jugador en dos `int` (no buscarla cada vez)
3. Leer la tecla con `Console.ReadKey(true).Key`
4. Calcular la posición **destino**; si es `#`, no moverse
5. Si es `$`, sumar y reemplazar por `.`
6. Redibujar con `Console.Clear()` (o `Console.SetCursorPosition(0, 0)` para evitar parpadeo)

**Errores típicos:** confundir `[fila, columna]` con `[x, y]`; salirse del arreglo en los bordes.
