# PR02 — Programación orientada a objetos y C# intermedio

> **Departamento:** Programación y Tecnología · **Profesor responsable:** Profesor de Programación de Videojuegos · **Clases:** 4 · **Correlativas:** PR01
>
> **Objetivos de aprendizaje**
> * Modelar entidades de un juego con clases, objetos y encapsulamiento
> * Usar herencia, interfaces y polimorfismo, y saber cuándo preferir composición
> * Entender la diferencia entre tipos por valor y por referencia (y por qué importa en Unity)
> * Usar características de C# que aparecen todo el tiempo en Unity: propiedades, enums, genéricos, eventos y LINQ
>
> **Conocimientos previos:** PR01

## Clase 1 — Clases y objetos

* Una **clase** es un molde; un **objeto** es una instancia concreta
```csharp
public class Personaje
{
    public string Nombre { get; }
    public int Vida { get; private set; }   // se lee desde afuera, se cambia solo desde adentro

    public Personaje(string nombre, int vidaInicial)
    {
        Nombre = nombre;
        Vida = vidaInicial;
    }

    public void RecibirDanio(int cantidad)
    {
        Vida = Math.Max(0, Vida - cantidad);
    }

    public bool EstaVivo => Vida > 0;   // propiedad calculada
}
```
* **Encapsulamiento**: el objeto protege su estado; nadie puede poner `Vida = -50` desde afuera
* **Modificadores**: `public`, `private`, `protected`, `internal`

## Clase 2 — Herencia, interfaces y polimorfismo

* **Herencia**: una clase extiende a otra ("es un")
* **Interfaz**: un contrato de lo que algo **puede hacer**
```csharp
public interface IDaniable
{
    void RecibirDanio(int cantidad);
}

public class Barril : IDaniable
{
    public void RecibirDanio(int cantidad) => Console.WriteLine("¡Bum!");
}
```
* **Polimorfismo**: tratar objetos distintos de la misma manera (`IDaniable objetivo` puede ser un enemigo, un barril o una puerta)
* **Composición sobre herencia**: en juegos, las jerarquías profundas (`Enemigo → EnemigoVolador → EnemigoVoladorQueDispara`) se rompen cuando aparece "un enemigo que vuela y además nada". La alternativa es **componer** comportamientos: un objeto *tiene* un componente de vuelo y uno de disparo. Unity está construido sobre esta idea (PR06)

## Clase 3 — Valor vs. referencia, enums y structs

* **Tipos por valor** (`int`, `float`, `bool`, `struct`): se **copian** al asignar
* **Tipos por referencia** (`class`): se copia la **referencia**; dos variables apuntan al mismo objeto
* En Unity, `Vector3` es un `struct`: `transform.position.x = 5;` **no compila** porque se modificaría una copia. Se hace:
```csharp
Vector3 p = transform.position;
p.x = 5;
transform.position = p;
```
* **`null`** y la `NullReferenceException`: el error más común en Unity
* **Enums** para estados con nombre:
```csharp
public enum EstadoEnemigo { Patrulla, Persecucion, Ataque, Muerto }
```

## Clase 4 — Genéricos, delegados, eventos y LINQ

* **Genéricos**: `List<T>`, `Dictionary<TKey, TValue>`; funciones que sirven para cualquier tipo
* **Delegados y eventos**: avisar que algo pasó sin saber quién escucha (base de los sistemas de eventos, PR09)
```csharp
public class Jugador
{
    public event Action<int>? OnVidaCambio;

    private int vida = 100;
    public void Curar(int cantidad)
    {
        vida += cantidad;
        OnVidaCambio?.Invoke(vida);
    }
}

// En otra clase:
jugador.OnVidaCambio += vida => Console.WriteLine($"Vida: {vida}");
```
* **Lambdas**: funciones cortas sin nombre (`x => x * 2`)
* **LINQ**: consultas sobre colecciones (`enemigos.Where(e => e.EstaVivo).OrderBy(e => e.Vida)`)
  * Cómodo en herramientas y menús. **Cuidado** en código que se ejecuta cada frame: genera basura de memoria (PR15)

## Errores frecuentes
* Hacer todo `public` "para que funcione"
* Herencias de 4 o 5 niveles
* Olvidar desuscribirse de eventos (el objeto destruido sigue recibiendo avisos)
* Modificar una copia de un `struct` creyendo que se modifica el original
* Usar LINQ dentro de un loop de juego que corre 60 veces por segundo

## Actividades prácticas
* [Ejercicios de PR02](../ejercicios/consignas/pr02/README.md) · [Resoluciones](../ejercicios/resultados/pr02/README.md)

## Criterios de evaluación
* Clases con responsabilidades claras y estado encapsulado
* Elección justificada entre herencia, interfaz y composición
* Uso correcto de eventos (suscripción y desuscripción)

## Bibliografía y material complementario
* [Microsoft Learn — Programación orientada a objetos en C#](https://learn.microsoft.com/es-es/dotnet/csharp/fundamentals/tutorials/oop)
* Libro: *The C# Player's Guide* — RB Whitaker
* Libro: *C# in Depth* — Jon Skeet (para profundizar)

## Autoevaluación
1. ¿Qué ventaja tiene una propiedad con `private set`?
2. ¿Por qué `transform.position.x = 5;` no compila en Unity?
3. Dá un ejemplo de jerarquía de herencia que se rompe y cómo lo resolvería la composición.
4. ¿Para qué sirve un evento? ¿Qué pasa si no te desuscribís?
5. ¿Por qué conviene evitar LINQ en código que se ejecuta cada frame?
