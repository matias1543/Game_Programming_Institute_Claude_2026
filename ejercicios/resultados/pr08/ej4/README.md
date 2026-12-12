# Resolución — Ejercicio 4: Juice

[Ver consigna](../../../consignas/pr08/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Guía:**
* El controlador expone eventos: `OnAterrizar(float velocidadImpacto)`, `OnSaltar`
* Un componente `FeedbackJugador` se suscribe y dispara hit stop, shake, partículas y sonido según la velocidad
* **Hit stop** con `Time.timeScale = 0` y espera con tiempo **no escalado** (`WaitForSecondsRealtime`); restaurar siempre (también si el objeto se destruye)
* Accesibilidad: una opción global que el componente de shake consulta

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using System.Collections;
using UnityEngine;

public class FeedbackJugador : MonoBehaviour
{
    [SerializeField] private ControladorConEventos controlador;   // expone OnAterrizar(float)
    [SerializeField] private ParticleSystem polvo;
    [SerializeField] private AudioSource fuente;
    [SerializeField] private AudioClip sonidoAterrizaje;
    [SerializeField] private SacudidaCamara sacudida;
    [SerializeField] private float velocidadFuerte = 15f;

    private Coroutine hitStop;

    private void OnEnable() => controlador.OnAterrizar += AlAterrizar;
    private void OnDisable()
    {
        controlador.OnAterrizar -= AlAterrizar;
        Time.timeScale = 1f;                       // restaurar siempre
    }

    private void AlAterrizar(float velocidadImpacto)
    {
        float intensidad = Mathf.InverseLerp(4f, velocidadFuerte, velocidadImpacto);   // 0 a 1

        polvo.Emit(Mathf.RoundToInt(Mathf.Lerp(4, 20, intensidad)));
        fuente.pitch = Random.Range(0.9f, 1.1f);
        fuente.PlayOneShot(sonidoAterrizaje, Mathf.Lerp(0.4f, 1f, intensidad));

        if (OpcionesAccesibilidad.ScreenShake) sacudida.Sacudir(0.3f * intensidad);
        if (velocidadImpacto >= velocidadFuerte && hitStop == null) hitStop = StartCoroutine(HitStop(0.06f));
    }

    private IEnumerator HitStop(float duracion)
    {
        Time.timeScale = 0f;
        yield return new WaitForSecondsRealtime(duracion);
        Time.timeScale = 1f;
        hitStop = null;
    }
}

public static class OpcionesAccesibilidad
{
    public static bool ScreenShake = true;     // la UI de opciones la cambia y se guarda (PR12)
}
```

</details>

## Cómo se llega

1. Agregá eventos al controlador
2. Creá un componente de feedback que se suscriba
3. Implementá cada efecto proporcional a la velocidad
4. Agregá el interruptor y probalo

## Errores frecuentes

* Llamar a partículas y sonido desde el controlador
* Hit stop que deja el `timeScale` en 0
* Shake sin opción para desactivarlo

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Eventos del controlador | 2 |
| Hit stop con tiempo no escalado y restaurado | 2 |
| Shake proporcional | 2 |
| Partículas y sonido con variación | 2 |
| Interruptor de accesibilidad | 2 |
