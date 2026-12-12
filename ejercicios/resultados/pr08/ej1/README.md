# Resolución — Ejercicio 1: Input System

[Ver consigna](../../../consignas/pr08/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Criterios:** las acciones están en un asset, el componente de input expone valores (`Movimiento`, `SaltoPresionado`) y el controlador no menciona teclas ni dispositivos. Ver el fragmento de la teoría.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using UnityEngine;
using UnityEngine.InputSystem;

// Lee el asset de acciones y expone valores; no sabe nada del personaje
public class EntradaJugador : MonoBehaviour
{
    [SerializeField] private InputActionReference moverse;
    [SerializeField] private InputActionReference saltar;
    [SerializeField] private InputActionReference interactuar;

    public Vector2 Movimiento { get; private set; }
    public bool SaltoPresionado { get; private set; }
    public bool SaltoMantenido { get; private set; }
    public bool InteractuarPresionado { get; private set; }

    private void OnEnable()
    {
        moverse.action.Enable();
        saltar.action.Enable();
        interactuar.action.Enable();
    }

    private void OnDisable()
    {
        moverse.action.Disable();
        saltar.action.Disable();
        interactuar.action.Disable();
    }

    private void Update()
    {
        Movimiento = Vector2.ClampMagnitude(moverse.action.ReadValue<Vector2>(), 1f);
        SaltoPresionado = saltar.action.WasPressedThisFrame();
        SaltoMantenido = saltar.action.IsPressed();
        InteractuarPresionado = interactuar.action.WasPressedThisFrame();
    }
}
```

</details>

**Asset de acciones:** Moverse (*Value, Vector2*) con *2D Vector Composite* WASD + flechas y *Left Stick*; Saltar (*Button*) con Espacio y *Button South*; Interactuar (*Button*) con E y *Button West*. El controlador del personaje solo lee `entrada.Movimiento`: nunca menciona teclas.

## Cómo se llega

1. Creá el asset con las 3 acciones
2. Agregá los bindings de teclado y joystick
3. Hacé el componente que expone valores
4. Hacé que el controlador lea solo esos valores

## Errores frecuentes

* `Keyboard.current` dentro del controlador
* Olvidar habilitar las acciones
* No probar con joystick

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Asset con 3 acciones y 2 dispositivos | 3 |
| Componente de input separado | 3 |
| El controlador no menciona teclas | 2 |
| Probado con ambos dispositivos | 2 |
