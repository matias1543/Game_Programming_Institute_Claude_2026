# Resolución — Ejercicio 2: Herencia vs. composición

[Ver consigna](../../../consignas/pr02/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Herencia:** `Enemigo → Volador → Murcielago`, `Enemigo → Caminante → Esqueleto`... el **fantasma** vuela **y** dispara **y** atraviesa paredes: no entra en ninguna rama sin duplicar código. La torreta "dispara" pero no se mueve.

**Composición:** el enemigo tiene una lista de comportamientos: `IMovimiento` (Vuelo, Caminata, Ninguno), `IAtaque` (Mordida, Disparo), `IColision` (Normal, Atraviesa). El fantasma = Vuelo + Disparo + Atraviesa.

**Elección:** composición, porque las combinaciones crecen y se arman sin clases nuevas. Es el modelo que usa Unity.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
public interface IMovimiento { void Mover(Enemigo e); }
public interface IAtaque { void Atacar(Enemigo e); }

public class Vuelo : IMovimiento { public void Mover(Enemigo e) => Console.WriteLine($"{e.Nombre} vuela."); }
public class Caminata : IMovimiento { public void Mover(Enemigo e) => Console.WriteLine($"{e.Nombre} camina."); }
public class Quieto : IMovimiento { public void Mover(Enemigo e) { } }
public class Mordida : IAtaque { public void Atacar(Enemigo e) => Console.WriteLine($"{e.Nombre} muerde."); }
public class Disparo : IAtaque { public void Atacar(Enemigo e) => Console.WriteLine($"{e.Nombre} dispara."); }

public class Enemigo
{
    public string Nombre { get; }
    public bool AtraviesaParedes { get; }
    private readonly IMovimiento movimiento;
    private readonly IAtaque ataque;

    public Enemigo(string nombre, IMovimiento movimiento, IAtaque ataque, bool atraviesaParedes = false)
    {
        Nombre = nombre;
        this.movimiento = movimiento;
        this.ataque = ataque;
        AtraviesaParedes = atraviesaParedes;
    }

    public void Turno()
    {
        movimiento.Mover(this);
        ataque.Atacar(this);
    }
}

// var enemigos = new[]
// {
//     new Enemigo("Murciélago", new Vuelo(), new Mordida()),
//     new Enemigo("Esqueleto arquero", new Caminata(), new Disparo()),
//     new Enemigo("Fantasma", new Vuelo(), new Disparo(), atraviesaParedes: true),
//     new Enemigo("Torreta", new Quieto(), new Disparo()),
// };
```

</details>

## Cómo se llega

1. Dibujá el árbol de herencia y ubicá cada enemigo
2. Marcá dónde un enemigo necesita algo de dos ramas
3. Separá las capacidades en piezas (movimiento, ataque, colisión)
4. Armá cada enemigo combinando piezas

## Errores frecuentes

* Herencia múltiple (C# no la permite) o clases como `VoladorQueDispara`
* Interfaces sin implementación reutilizable
* Elegir sin justificar

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Explica dónde se rompe la herencia | 3 |
| Composición que arma los 4 enemigos sin clases nuevas | 4 |
| Elección justificada | 2 |
| Relación con los componentes de Unity | 1 |
