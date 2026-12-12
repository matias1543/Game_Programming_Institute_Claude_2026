# Resolución — Ejercicio 1: Modelar personajes

[Ver consigna](../../../consignas/pr02/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Fragmento de referencia** (ver también la teoría de PR02):
```csharp
public class Personaje
{
    public string Nombre { get; }
    public int VidaMaxima { get; }
    public int Vida { get; private set; }
    public event Action<Personaje>? OnMuerte;

    public Personaje(string nombre, int vidaMaxima)
    {
        Nombre = nombre;
        VidaMaxima = vidaMaxima;
        Vida = vidaMaxima;
    }

    public void RecibirDanio(int cantidad)
    {
        if (Vida == 0 || cantidad <= 0) return;
        Vida = Math.Max(0, Vida - cantidad);
        if (Vida == 0) OnMuerte?.Invoke(this);
    }

    public void Curar(int cantidad) => Vida = Math.Min(VidaMaxima, Vida + Math.Max(0, cantidad));
}
```
**Decisiones a justificar:** ¿qué pasa si se cura a alguien muerto? ¿se puede recibir daño negativo?

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
public class Personaje
{
    public string Nombre { get; }
    public int VidaMaxima { get; }
    public int Vida { get; private set; }
    public int Ataque { get; }
    public int Defensa { get; }
    public bool EstaVivo => Vida > 0;
    public event Action<Personaje>? OnMuerte;

    public Personaje(string nombre, int vidaMaxima, int ataque, int defensa)
    {
        Nombre = nombre;
        VidaMaxima = vidaMaxima;
        Vida = vidaMaxima;
        Ataque = ataque;
        Defensa = defensa;
    }

    public void RecibirDanio(int cantidad)
    {
        if (!EstaVivo || cantidad <= 0) return;
        Vida = Math.Max(0, Vida - cantidad);
        if (Vida == 0) OnMuerte?.Invoke(this);
    }

    public void Curar(int cantidad)
    {
        if (!EstaVivo || cantidad <= 0) return; // decisión: no se revive con una curación
        Vida = Math.Min(VidaMaxima, Vida + cantidad);
    }

    public void Atacar(Personaje objetivo, Random azar)
    {
        int danio = Math.Max(1, Ataque + azar.Next(-2, 3) - objetivo.Defensa);
        objetivo.RecibirDanio(danio);
        Console.WriteLine($"{Nombre} golpea a {objetivo.Nombre} por {danio}.");
    }
}

// Uso en el combate:
// var heroe = new Personaje("Ana", 100, 15, 4);
// var monstruo = new Personaje("Ogro", 80, 12, 2);
// monstruo.OnMuerte += p => Console.WriteLine($"{p.Nombre} cae derrotado.");
// while (heroe.EstaVivo && monstruo.EstaVivo) { heroe.Atacar(monstruo, azar); if (monstruo.EstaVivo) monstruo.Atacar(heroe, azar); }
```

</details>

## Cómo se llega

1. Listá qué datos tiene un personaje y cuáles se pueden cambiar desde afuera
2. Hacé el setter de `Vida` privado y cambiala solo con métodos
3. Agregá el evento y dispararlo una sola vez, cuando la vida llega a 0
4. Reescribí el combate usando solo los métodos públicos

## Errores frecuentes

* Vida con setter público
* Disparar `OnMuerte` cada vez que se recibe daño estando en 0
* Aceptar daño negativo (que cura)

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Vida encapsulada (setter privado) | 3 |
| Evento OnMuerte que se dispara una sola vez | 2 |
| Combate reescrito con las clases | 3 |
| Decisiones de casos límite justificadas | 2 |
