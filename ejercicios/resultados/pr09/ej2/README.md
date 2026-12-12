# Resolución — Ejercicio 2: Máquina de estados

[Ver consigna](../../../consignas/pr09/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Comparación esperable:**

| | `enum` + `switch` | Patrón State |
|---|---|---|
| Líneas | Menos | Más (una clase por estado) |
| Agregar un estado | Tocar el `switch` | Agregar una clase |
| Legibilidad con 4 estados | Alta | Media |
| Legibilidad con 15 estados | Baja | Alta |

**Para este enemigo (4 estados):** `enum` + `switch` es suficiente. El patrón State se justifica cuando los estados tienen mucha lógica propia o el enemigo crece.

### Respuesta de referencia

<details>
<summary>Respuesta completa: las dos versiones (abrir después de intentarlo)</summary>

```csharp
// Versión 1: enum + switch
public enum EstadoEnemigo { Patrulla, Persecucion, Ataque, Retirada }

public class EnemigoSwitch : MonoBehaviour
{
    [SerializeField] private float rangoVision = 8f, rangoAtaque = 1.5f;
    [SerializeField] private Vida vida;
    [SerializeField] private Transform jugador;
    private EstadoEnemigo estado = EstadoEnemigo.Patrulla;

    private void Update()
    {
        float d = Vector3.Distance(transform.position, jugador.position);
        if (vida.Actual < vida.Maxima * 0.25f) estado = EstadoEnemigo.Retirada;

        switch (estado)
        {
            case EstadoEnemigo.Patrulla:
                Patrullar();
                if (d < rangoVision) estado = EstadoEnemigo.Persecucion;
                break;
            case EstadoEnemigo.Persecucion:
                MoverHacia(jugador.position);
                if (d < rangoAtaque) estado = EstadoEnemigo.Ataque;
                else if (d > rangoVision * 1.5f) estado = EstadoEnemigo.Patrulla;
                break;
            case EstadoEnemigo.Ataque:
                Atacar();
                if (d > rangoAtaque) estado = EstadoEnemigo.Persecucion;
                break;
            case EstadoEnemigo.Retirada:
                MoverHacia(transform.position + (transform.position - jugador.position));
                break;
        }
    }

    private void Patrullar() { /* ir entre puntos */ }
    private void MoverHacia(Vector3 p) { /* mover con velocidad */ }
    private void Atacar() { /* respetar el cooldown */ }
}

// Versión 2: patrón State
public interface IEstado
{
    void Entrar();
    void Actualizar();
    void Salir();
}

public class Persecucion : IEstado
{
    private readonly EnemigoState e;
    public Persecucion(EnemigoState e) => this.e = e;
    public void Entrar() => e.Animar("Correr");
    public void Actualizar()
    {
        e.MoverHacia(e.Jugador.position);
        if (e.DistanciaAlJugador < e.RangoAtaque) e.Cambiar(e.Ataque);
        else if (e.DistanciaAlJugador > e.RangoVision * 1.5f) e.Cambiar(e.Patrulla);
    }
    public void Salir() { }
}
// EnemigoState guarda Patrulla, Persecucion, Ataque y Retirada como instancias,
// llama a actual.Actualizar() en Update y tiene Cambiar(nuevo): actual.Salir(); actual = nuevo; actual.Entrar();
```

</details>

## Cómo se llega

1. Dibujá el diagrama de estados y transiciones
2. Implementá con `enum` + `switch`
3. Pasá cada estado a una clase con `Entrar`, `Actualizar`, `Salir`
4. Contá líneas y probá agregar un estado en las dos

## Errores frecuentes

* Transiciones dispersas que se contradicen
* Estados que no limpian al salir
* Comparar sin datos

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Versión enum + switch con 4 estados | 3 |
| Versión State con transiciones correctas | 3 |
| Comparación con los 3 criterios | 3 |
| Elección justificada | 1 |
