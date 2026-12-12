# Resolución — Ejercicio 3: Adiviná el número

[Ver consigna](../../../consignas/pr01/ej3.md)

**Por qué alcanzan 7 intentos:** con búsqueda binaria cada respuesta descarta la mitad: 100 → 50 → 25 → 13 → 7 → 4 → 2 → 1. Como 2⁷ = 128 ≥ 100, 7 intentos alcanzan siempre.

**Pseudocódigo:**
```
secreto = aleatorio entre 1 y 100
intentos = 0
mientras intentos < 7:
    leer número (repetir si no es válido o está fuera de rango)
    intentos += 1
    si número == secreto: ganar y salir
    si número < secreto: decir "más alto" sino "más bajo"
perder: mostrar el secreto
```
<details>
<summary>Implementación completa (abrir después de intentarlo)</summary>

```csharp
var random = new Random();
bool jugarOtraVez = true;

while (jugarOtraVez)
{
    int secreto = random.Next(1, 101); // Next es exclusivo en el máximo
    bool gano = false;

    for (int intento = 1; intento <= 7 && !gano; intento++)
    {
        int numero = LeerNumero($"Intento {intento}/7: ", 1, 100);
        if (numero == secreto) gano = true;
        else Console.WriteLine(numero < secreto ? "Más alto" : "Más bajo");
    }

    Console.WriteLine(gano ? "¡Ganaste!" : $"Perdiste. Era {secreto}.");
    Console.Write("¿Otra vez? (s/n): ");
    jugarOtraVez = (Console.ReadLine() ?? "").Trim().ToLower() == "s";
}

static int LeerNumero(string mensaje, int min, int max)
{
    while (true)
    {
        Console.Write(mensaje);
        if (int.TryParse(Console.ReadLine(), out int n) && n >= min && n <= max)
            return n;
        Console.WriteLine($"Ingresá un número entre {min} y {max}.");
    }
}
```
</details>
