# Resolución — Ejercicio 2: Vida y combate

[Ver consigna](../../../consignas/pr10/ej2.md)

**Estructura sugerida:**
```csharp
public readonly struct DatosDanio
{
    public readonly int Cantidad;
    public readonly Vector3 Punto;
    public readonly Vector3 Empuje;
    public readonly GameObject Origen;

    public DatosDanio(int cantidad, Vector3 punto, Vector3 empuje, GameObject origen)
    {
        Cantidad = cantidad; Punto = punto; Empuje = empuje; Origen = origen;
    }
}
```
* El ataque (ScriptableObject) define daño, `inicio`, `duracionActiva`, `recuperacion`, empuje
* Durante la ventana activa: `OverlapBox` en la posición de la hitbox; un `HashSet<Vida>` de golpeados en este ataque, que se vacía al empezar el siguiente
