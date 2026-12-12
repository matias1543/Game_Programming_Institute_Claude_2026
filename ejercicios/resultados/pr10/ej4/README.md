# Resolución — Ejercicio 4: Menús

[Ver consigna](../../../consignas/pr10/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Criterios:** `Time.timeScale = 0` en pausa y la UI animada con tiempo no escalado; opciones que se guardan (PR12) y se aplican al iniciar; el foco inicial asignado para navegar con joystick (`EventSystem.SetSelectedGameObject` en uGUI, o el foco en UI Toolkit).

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using UnityEngine;
using UnityEngine.EventSystems;

public class MenuPausa : MonoBehaviour
{
    [SerializeField] private GameObject panel;
    [SerializeField] private GameObject primerBoton;     // foco inicial para joystick

    public bool Pausado { get; private set; }

    public void AlternarPausa()
    {
        Pausado = !Pausado;
        Time.timeScale = Pausado ? 0f : 1f;
        panel.SetActive(Pausado);
        if (Pausado) EventSystem.current.SetSelectedGameObject(primerBoton);
        AudioListener.pause = Pausado;
    }

    private void OnDestroy() => Time.timeScale = 1f;      // no dejar el juego congelado al cambiar de escena
}

public class MenuOpciones : MonoBehaviour
{
    [SerializeField] private UnityEngine.Audio.AudioMixer mezclador;

    // Los sliders llaman a estos métodos; los valores se guardan (PR12) y se aplican al iniciar
    public void CambiarVolumen(float lineal)
    {
        float db = lineal <= 0.0001f ? -80f : Mathf.Log10(lineal) * 20f;
        mezclador.SetFloat("VolumenMaestro", db);
        PlayerPrefs.SetFloat("volumen", lineal);
    }

    public void CambiarPantallaCompleta(bool activa)
    {
        Screen.fullScreen = activa;
        PlayerPrefs.SetInt("pantallaCompleta", activa ? 1 : 0);
    }
}
```

</details>

**Para animar la UI durante la pausa:** en el `Animator` del panel, *Update Mode = Unscaled Time*; en código, usar `Time.unscaledDeltaTime`. El volumen del mezclador está en decibeles: por eso se convierte el valor lineal del slider con `Log10`.

## Cómo se llega

1. Hacé el flujo de pantallas en papel
2. Implementá la pausa con `timeScale`
3. Agregá opciones que se guardan
4. Probá todo con joystick, sin mouse

## Errores frecuentes

* UI que se congela en la pausa
* Sin foco inicial: el joystick no puede navegar
* Volumen lineal en el mezclador (que usa decibeles)

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Menú principal, pausa y opciones | 3 |
| timeScale con UI en tiempo no escalado | 2 |
| Opciones que se guardan y aplican | 2 |
| Navegable con teclado y joystick | 2 |
| UI sin estado del juego | 1 |
