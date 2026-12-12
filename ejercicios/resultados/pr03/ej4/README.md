# Resolución — Ejercicio 4: Semillas y mezcla

[Ver consigna](../../../consignas/pr03/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Fisher–Yates:**
```
para i desde n-1 hasta 1:
    j = aleatorio entre 0 e i (inclusive)
    intercambiar elementos i y j
```
**Error frecuente:** elegir `j` entre 0 y n−1 en cada paso: produce mezclas sesgadas.

**Semilla:** `new Random(1234)` genera siempre la misma secuencia → mismas cuevas y mismo mazo. Sirve para **reproducir bugs**, compartir niveles ("semilla del día") y testear.

**Random walk:** empezar en el centro, moverse en una dirección al azar N pasos y "cavar" cada celda visitada.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
// Fisher–Yates
void Mezclar<T>(T[] mazo, Random azar)
{
    for (int i = mazo.Length - 1; i > 0; i--)
    {
        int j = azar.Next(0, i + 1);          // entre 0 e i, inclusive
        (mazo[i], mazo[j]) = (mazo[j], mazo[i]);
    }
}

string[] palos = { "espada", "basto", "oro", "copa" };
int[] numeros = { 1, 2, 3, 4, 5, 6, 7, 10, 11, 12 };
var mazo = palos.SelectMany(p => numeros.Select(n => $"{n} de {p}")).ToArray(); // 40 cartas

var a = (string[])mazo.Clone();
var b = (string[])mazo.Clone();
Mezclar(a, new Random(1234));
Mezclar(b, new Random(1234));
Console.WriteLine($"Misma semilla, mismo orden: {a.SequenceEqual(b)}");   // True
Console.WriteLine(string.Join(", ", a.Take(5)));

// Cueva con random walk
char[,] GenerarCueva(int ancho, int alto, int pasos, int semilla)
{
    var azar = new Random(semilla);
    var cueva = new char[alto, ancho];
    for (int f = 0; f < alto; f++)
        for (int c = 0; c < ancho; c++) cueva[f, c] = '#';

    int x = ancho / 2, y = alto / 2;
    for (int i = 0; i < pasos; i++)
    {
        cueva[y, x] = '.';
        switch (azar.Next(4))
        {
            case 0: x++; break;
            case 1: x--; break;
            case 2: y++; break;
            default: y--; break;
        }
        x = Math.Clamp(x, 1, ancho - 2);   // no tocar el borde
        y = Math.Clamp(y, 1, alto - 2);
    }
    return cueva;
}

var cueva = GenerarCueva(40, 20, 600, 42);
for (int f = 0; f < 20; f++)
{
    for (int c = 0; c < 40; c++) Console.Write(cueva[f, c]);
    Console.WriteLine();
}
```

</details>

**Por qué sirve repetir la misma cueva:** para reproducir un bug que apareció en una cueva concreta, compartir una "semilla del día" entre jugadores, y escribir tests que comparen siempre el mismo resultado.

## Cómo se llega

1. Implementá Fisher–Yates recorriendo de atrás hacia adelante
2. Mezclá dos copias con la misma semilla y compará
3. Para la cueva: empezá en el centro, caminá al azar y cavá
4. Limitá el caminante para que no toque el borde

## Errores frecuentes

* Elegir `j` entre 0 y n−1 en cada paso (mezcla sesgada)
* Crear un `new Random()` dentro del loop
* Que el caminante se salga del arreglo

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Fisher–Yates correcto | 3 |
| Demostración de la semilla | 2 |
| Cueva con random walk sin salirse del borde | 3 |
| Explicación de la utilidad | 2 |
