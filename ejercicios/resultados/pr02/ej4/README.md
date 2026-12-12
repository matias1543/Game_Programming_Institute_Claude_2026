# Resolución — Ejercicio 4: Eventos y LINQ

[Ver consigna](../../../consignas/pr02/ej4.md)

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
