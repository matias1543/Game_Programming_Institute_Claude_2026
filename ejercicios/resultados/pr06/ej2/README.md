# Resolución — Ejercicio 2: Componentes reutilizables

[Ver consigna](../../../consignas/pr06/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Fragmento del Oscilador:**
```csharp
public class Oscilador : MonoBehaviour
{
    [SerializeField] private float amplitud = 0.5f;
    [SerializeField] private float frecuencia = 1f;
    private Vector3 inicio;

    private void Awake() => inicio = transform.localPosition;

    private void Update()
    {
        float desplazamiento = Mathf.Sin(Time.time * frecuencia * 2f * Mathf.PI) * amplitud;
        transform.localPosition = inicio + Vector3.up * desplazamiento;
    }
}
```
**Criterio clave:** cada componente hace **una** cosa y se combinan sin conocerse.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using UnityEngine;

public class Rotador : MonoBehaviour
{
    [SerializeField] private Vector3 gradosPorSegundo = new(0f, 90f, 0f);
    private void Update() => transform.Rotate(gradosPorSegundo * Time.deltaTime);
}

public class Parpadeo : MonoBehaviour
{
    [SerializeField] private Renderer objetivo;
    [SerializeField, Min(0.05f)] private float intervalo = 0.5f;

    private async void Start()
    {
        // Awaitable (Unity 6): se cancela sola cuando el objeto se destruye
        try
        {
            while (true)
            {
                objetivo.enabled = !objetivo.enabled;
                await Awaitable.WaitForSecondsAsync(intervalo, destroyCancellationToken);
            }
        }
        catch (System.OperationCanceledException) { }
    }
}
```

</details>

**Combinaciones de ejemplo (solo Inspector):** moneda = Rotador + Oscilador; luz de alarma = Parpadeo; plataforma flotante = Oscilador con amplitud 2 y frecuencia 0,25; ítem raro = los tres. Cada clase va en su propio archivo con el mismo nombre que la clase.

## Cómo se llega

1. Hacé un componente por comportamiento, con valores expuestos
2. Guardá la posición inicial en `Awake` para el oscilador
3. Elegí corrutina o `Awaitable` para el parpadeo
4. Combiná en la escena sin tocar código

## Errores frecuentes

* Oscilar sumando a la posición cada frame (se va acumulando)
* Un componente que hace las tres cosas
* Corrutinas que siguen corriendo con el objeto desactivado sin controlarlo

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Tres componentes independientes | 3 |
| Oscilador con Sin y posición inicial guardada | 2 |
| Parpadeo con corrutina o Awaitable que se cancela | 2 |
| Combinaciones sin tocar código | 3 |
