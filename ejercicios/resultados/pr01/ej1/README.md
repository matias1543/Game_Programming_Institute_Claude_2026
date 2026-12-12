# Resolución — Ejercicio 1: Primer programa

[Ver consigna](../../../consignas/pr01/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Guía:**
1. Pedir el nombre con `Console.ReadLine()`
2. Pedir la clase en un `while` hasta que sea válida (comparar en minúsculas: `.Trim().ToLower()`)
3. Con un `switch` asignar vida, ataque y defensa
4. Mostrar la ficha con interpolación de texto: `$"Vida: {vida}"`

**Errores típicos:** no contemplar mayúsculas o espacios; `ReadLine()` puede devolver `null` (usar `?? ""`).

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
// Program.cs — ficha de personaje
Console.Write("Nombre del jugador: ");
string nombre = (Console.ReadLine() ?? "").Trim();
if (nombre == "") nombre = "Sin nombre";

string clase = "";
while (clase != "guerrero" && clase != "mago" && clase != "arquero")
{
    Console.Write("Clase (guerrero, mago, arquero): ");
    clase = (Console.ReadLine() ?? "").Trim().ToLower();
    if (clase != "guerrero" && clase != "mago" && clase != "arquero")
        Console.WriteLine("Clase no válida. Probá de nuevo.");
}

(int vida, int ataque, int defensa) = clase switch
{
    "guerrero" => (120, 12, 8),
    "mago" => (70, 18, 3),
    _ => (90, 14, 5) // arquero
};

Console.WriteLine();
Console.WriteLine($"=== {nombre} ({clase}) ===");
Console.WriteLine($"Vida:    {vida}");
Console.WriteLine($"Ataque:  {ataque}");
Console.WriteLine($"Defensa: {defensa}");
```

</details>

**Salida de ejemplo:**
```
Nombre del jugador: Ana
Clase (guerrero, mago, arquero): Druida
Clase no válida. Probá de nuevo.
Clase (guerrero, mago, arquero):  MAGO 

=== Ana (mago) ===
Vida:    70
Ataque:  18
Defensa: 3
```

## Cómo se llega

1. Escribí primero los pasos en castellano: pedir nombre, pedir clase hasta que sea válida, elegir valores, mostrar
2. Normalizá la entrada (`Trim().ToLower()`) antes de comparar
3. Usá un `switch` (o una expresión `switch`) para asignar los tres valores juntos
4. Probá con mayúsculas, espacios y una clase inválida

## Errores frecuentes

* Comparar sin normalizar: "Mago" no coincide con "mago"
* No contemplar que `ReadLine()` devuelva `null`
* Pedir la clase una sola vez sin repetir

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Pide nombre y clase | 2 |
| Valida la clase con mayúsculas y espacios | 3 |
| Asigna estadísticas según la clase | 3 |
| Ficha clara | 2 |
