# Resolución — Ejercicio 3: Eventos

[Ver consigna](../../../consignas/pr09/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Diseño esperado:**
* `Vida` expone `event Action<int, int> OnVidaCambio` (actual, máxima) y `event Action<DatosDanio> OnDanio`
* `BarraVida`, `SonidoDanio`, `ShakeDanio` y `Estadisticas` se suscriben en `OnEnable` y se desuscriben en `OnDisable`
* Tabla en el README: evento → emisor → receptores

**Alternativa válida:** canal de eventos con ScriptableObject si los receptores están en otra escena o son sistemas globales.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using System;
using UnityEngine;

public class Vida : MonoBehaviour
{
    [SerializeField] private int maxima = 100;
    public int Actual { get; private set; }
    public int Maxima => maxima;

    public event Action<int, int> OnVidaCambio;     // actual, máxima
    public event Action<int> OnDanio;               // cantidad

    private void Awake() => Actual = maxima;

    public void RecibirDanio(int cantidad)
    {
        if (cantidad <= 0 || Actual == 0) return;
        Actual = Mathf.Max(0, Actual - cantidad);
        OnDanio?.Invoke(cantidad);
        OnVidaCambio?.Invoke(Actual, maxima);
    }
}

public class BarraVida : MonoBehaviour
{
    [SerializeField] private Vida vida;
    [SerializeField] private UnityEngine.UI.Image relleno;

    private void OnEnable() => vida.OnVidaCambio += Actualizar;
    private void OnDisable() => vida.OnVidaCambio -= Actualizar;
    private void Actualizar(int actual, int maxima) => relleno.fillAmount = (float)actual / maxima;
}

public class EstadisticasDanio : MonoBehaviour
{
    [SerializeField] private Vida vida;
    public int DanioTotalRecibido { get; private set; }

    private void OnEnable() => vida.OnDanio += Sumar;
    private void OnDisable() => vida.OnDanio -= Sumar;
    private void Sumar(int cantidad) => DanioTotalRecibido += cantidad;
}
// SonidoDanio y ShakeDanio siguen el mismo esquema: suscribirse en OnEnable, desuscribirse en OnDisable
```

</details>

| Evento | Emisor | Receptores |
|---|---|---|
| `OnVidaCambio(actual, máxima)` | `Vida` | `BarraVida` |
| `OnDanio(cantidad)` | `Vida` | `SonidoDanio`, `ShakeDanio`, `EstadisticasDanio` |

## Cómo se llega

1. Definí los eventos de `Vida`
2. Hacé cada receptor en su propio componente
3. Suscribí en `OnEnable` y desuscribí en `OnDisable`
4. Documentá la tabla de emisor y receptores

## Errores frecuentes

* `Vida` con referencias a la barra o al audio
* Olvidar desuscribirse
* Eventos sin datos (el receptor tiene que preguntar)

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Vida no conoce a los receptores | 3 |
| 4 receptores suscriptos | 3 |
| Desuscripción en OnDisable | 2 |
| Tabla emisor y receptores | 2 |
