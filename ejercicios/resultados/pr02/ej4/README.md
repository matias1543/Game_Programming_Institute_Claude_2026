# Resolución — Ejercicio 4: Eventos y LINQ

[Ver consigna](../../../consignas/pr02/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Guía:**
* Clase `Registro` con una lista de entradas (`record Entrada(string Tipo, string Personaje, int Valor)`)
* Suscribir el registro a los eventos de los personajes
* Consultas LINQ al final:
```csharp
var danioPorPersonaje = entradas.Where(e => e.Tipo == "danio")
                                .GroupBy(e => e.Personaje)
                                .Select(g => (g.Key, Total: g.Sum(e => e.Valor)));
var golpeMasFuerte = entradas.Where(e => e.Tipo == "danio").MaxBy(e => e.Valor);
int curaciones = entradas.Count(e => e.Tipo == "curacion");
```
**LINQ acá está bien** porque se ejecuta **una vez** al final. En un loop de 60 fps, cada consulta asigna memoria (iteradores, lambdas) y genera basura.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
public record Entrada(string Tipo, string Personaje, int Valor);

public class Registro
{
    private readonly List<Entrada> entradas = new();

    public void Observar(Personaje p)
    {
        p.OnDanio += (quien, cantidad) => entradas.Add(new Entrada("danio", quien.Nombre, cantidad));
        p.OnCuracion += (quien, cantidad) => entradas.Add(new Entrada("curacion", quien.Nombre, cantidad));
        p.OnMuerte += quien => entradas.Add(new Entrada("muerte", quien.Nombre, 0));
    }

    public void Resumen()
    {
        var danioPorPersonaje = entradas.Where(e => e.Tipo == "danio")
                                        .GroupBy(e => e.Personaje)
                                        .Select(g => new { Personaje = g.Key, Total = g.Sum(e => e.Valor) });
        foreach (var d in danioPorPersonaje)
            Console.WriteLine($"{d.Personaje} recibió {d.Total} de daño en total.");

        var golpe = entradas.Where(e => e.Tipo == "danio").MaxBy(e => e.Valor);
        if (golpe != null) Console.WriteLine($"Golpe más fuerte: {golpe.Valor} a {golpe.Personaje}.");

        Console.WriteLine($"Curaciones: {entradas.Count(e => e.Tipo == "curacion")}");
    }
}

// En Personaje se agregan los eventos y se disparan en RecibirDanio y Curar:
// public event Action<Personaje, int>? OnDanio;
// public event Action<Personaje, int>? OnCuracion;
```

</details>

## Cómo se llega

1. Agregá los eventos a `Personaje` y dispararlos en cada cambio
2. Creá `Registro` y suscribilo desde afuera
3. Escribí cada consulta LINQ por separado y probala
4. Explicá cuántas veces se ejecuta cada consulta

## Errores frecuentes

* Que `Personaje` conozca a `Registro`
* `MaxBy` sobre una lista vacía (devuelve `null`)
* Decir que LINQ es "lento" sin explicar la basura de memoria

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Eventos de daño, curación y muerte | 3 |
| Registro suscripto sin acoplar a Personaje | 2 |
| 3 consultas LINQ correctas | 3 |
| Explicación de por qué no en el loop | 2 |
