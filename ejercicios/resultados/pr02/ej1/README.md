# Resolución — Ejercicio 1: Modelar personajes

[Ver consigna](../../../consignas/pr02/ej1.md)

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
