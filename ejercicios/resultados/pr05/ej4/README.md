# Resolución — Ejercicio 4: Espacios de coordenadas

[Ver consigna](../../../consignas/pr05/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Guía:**
* Boca del cañón: un `Transform` hijo vacío ubicado en la punta (`boca.position` ya está en mundo); o `arma.TransformPoint(offsetLocal)`
* Mouse: `Camera.main.ScreenToWorldPoint` (2D) o un **raycast** desde la cámara (`Camera.ScreenPointToRay`) contra el piso (3D)
* `TransformPoint` convierte un **punto** (aplica posición, rotación y escala); `TransformDirection` convierte una **dirección** (solo rotación)

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using UnityEngine;
using UnityEngine.InputSystem;

public class ArmaApuntada : MonoBehaviour
{
    [SerializeField] private Transform boca;             // hijo vacío en la punta del cañón
    [SerializeField] private Camera camara;
    [SerializeField] private LayerMask capaPiso;
    [SerializeField] private Bala prefabBala;

    private void Update()
    {
        if (Mouse.current == null) return;

        // Pantalla -> mundo con un rayo contra el piso (3D)
        Ray rayo = camara.ScreenPointToRay(Mouse.current.position.ReadValue());
        if (Physics.Raycast(rayo, out RaycastHit hit, 200f, capaPiso))
        {
            Vector3 objetivo = hit.point;
            objetivo.y = transform.position.y;          // apuntar en el plano horizontal
            transform.LookAt(objetivo);
        }

        if (Mouse.current.leftButton.wasPressedThisFrame)
        {
            // boca.position ya está en espacio de mundo; equivale a
            // transform.TransformPoint(boca.localPosition) si boca es hijo directo
            Bala b = Instantiate(prefabBala, boca.position, boca.rotation);
            b.Disparar(boca.forward);                   // forward ya es una dirección de mundo
        }
    }
}
```

</details>

**Con mis palabras:** `TransformPoint` toma un **punto** expresado respecto del objeto ("medio metro adelante del arma") y devuelve dónde queda en el mundo, aplicando posición, rotación y escala. `TransformDirection` toma una **dirección** ("hacia adelante del arma") y la gira según la rotación del objeto, sin moverla ni escalarla.

## Cómo se llega

1. Poné un objeto vacío en la punta del arma
2. Usá su posición de mundo para instanciar
3. Para el mouse: rayo desde la cámara contra el piso
4. Explicá la diferencia probando con un arma escalada

## Errores frecuentes

* Instanciar en la posición del jugador
* Usar `ScreenToWorldPoint` en 3D sin dar profundidad
* Usar `TransformPoint` para una dirección

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Disparo desde la boca en mundo | 3 |
| Pantalla a mundo con raycast | 3 |
| Explicación de TransformPoint y TransformDirection | 4 |
