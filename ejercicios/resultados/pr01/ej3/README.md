# Resolución — Ejercicio 3: Adiviná el número

[Ver consigna](../../../consignas/pr01/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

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

### Respuesta de referencia

La implementación completa ya está en la sección anterior. Cómo verificar que funciona:
* Jugá aplicando búsqueda binaria (50, después 25 o 75...): siempre llegás en 7 intentos o menos
* Probá entradas inválidas: texto, 0, 101, vacío. El programa tiene que volver a pedir sin gastar un intento

## Cómo se llega

1. Calculá por qué alcanzan 7 intentos (2⁷ = 128 ≥ 100)
2. Escribí el pseudocódigo del loop de intentos
3. Separá la lectura validada en una función `LeerNumero`
4. Agregá el loop externo para jugar otra vez

## Errores frecuentes

* `Random.Next(1, 100)` nunca devuelve 100: el máximo es exclusivo
* Contar un intento cuando la entrada es inválida
* Mezclar la validación con la lógica del juego

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Juego completo con 7 intentos | 4 |
| Validación de entrada | 2 |
| Jugar otra vez | 2 |
| Explicación de los 7 intentos | 2 |
