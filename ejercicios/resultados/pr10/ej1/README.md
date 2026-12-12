# Resolución — Ejercicio 1: Interacción

[Ver consigna](../../../consignas/pr10/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Pseudocódigo del detector (en el jugador):**
```
cada frame:
    candidatos = OverlapSphere(posición, radio, capaInteractuable)
    elegido = el candidato con IInteractuable más cercano (o más alineado con la mirada)
    mostrar u ocultar el aviso con elegido.TextoAyuda
    si se presionó Interactuar y hay elegido: elegido.Interactuar(this)
```
**Decisión:** `OverlapSphere` con buffer (sin basura) o lista mantenida con triggers (`OnTriggerEnter/Exit`). Las dos sirven; la de triggers evita consultar cada frame.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using UnityEngine;

public interface IInteractuable
{
    string TextoAyuda { get; }
    void Interactuar(GameObject quien);
}

public class Puerta : MonoBehaviour, IInteractuable
{
    private bool abierta;
    public string TextoAyuda => abierta ? "Cerrar puerta" : "Abrir puerta";
    public void Interactuar(GameObject quien)
    {
        abierta = !abierta;
        transform.localRotation = Quaternion.Euler(0f, abierta ? 90f : 0f, 0f);
    }
}

public class DetectorInteraccion : MonoBehaviour
{
    [SerializeField] private float radio = 2f;
    [SerializeField] private LayerMask capaInteractuable;
    [SerializeField] private TMPro.TMP_Text aviso;
    [SerializeField] private EntradaJugador entrada;

    private readonly Collider[] buffer = new Collider[16];
    private IInteractuable elegido;

    private void Update()
    {
        elegido = null;
        float mejor = float.MaxValue;
        int n = Physics.OverlapSphereNonAlloc(transform.position, radio, buffer, capaInteractuable);
        for (int i = 0; i < n; i++)
        {
            if (!buffer[i].TryGetComponent(out IInteractuable candidato)) continue;
            float d = (buffer[i].transform.position - transform.position).sqrMagnitude;
            if (d < mejor) { mejor = d; elegido = candidato; }
        }

        aviso.gameObject.SetActive(elegido != null);
        if (elegido == null) return;
        aviso.text = $"[E] {elegido.TextoAyuda}";
        if (entrada.InteractuarPresionado) elegido.Interactuar(gameObject);
    }
}
// Palanca y Cofre implementan la misma interfaz; el detector no cambia
```

</details>

## Cómo se llega

1. Definí la interfaz con lo mínimo: texto e interactuar
2. Implementá un objeto y probalo
3. Hacé el detector del más cercano
4. Agregá los otros dos objetos sin tocar el detector

## Errores frecuentes

* Un `if` por tipo de objeto en el detector
* Buscar con `FindObjectsByType` cada frame
* No ocultar el aviso cuando no hay nada

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Interfaz común con 3 implementaciones | 3 |
| Detector del más cercano | 3 |
| Aviso con el texto del objeto | 2 |
| El detector no conoce los tipos concretos | 2 |
