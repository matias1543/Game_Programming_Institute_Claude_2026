# Resolución — Ejercicio 3: Multijugador local

[Ver consigna](../../../consignas/pr17/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Guía:** componente `PlayerInputManager` (Input System) con el prefab del jugador; *Join Behavior* al presionar un botón; cámara compartida que encuadra a todos o pantalla dividida.

**Comparación esperada:** el local no necesita autoridad, sincronización ni latencia; se hace en una fracción del tiempo. Por eso es el punto de partida recomendado para un primer juego multijugador.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using UnityEngine;
using UnityEngine.InputSystem;

// En el mismo objeto que el PlayerInputManager
public class GestorJugadoresLocales : MonoBehaviour
{
    [SerializeField] private Transform[] puntosAparicion;
    [SerializeField] private Color[] colores = { Color.red, Color.blue, Color.green, Color.yellow };

    // PlayerInputManager con Notification Behavior = Send Messages llama a este método
    private void OnPlayerJoined(PlayerInput jugador)
    {
        int i = jugador.playerIndex;
        jugador.transform.position = puntosAparicion[i % puntosAparicion.Length].position;
        jugador.GetComponentInChildren<Renderer>().material.color = colores[i % colores.Length];
        Debug.Log($"Se unió el jugador {i + 1} con {jugador.currentControlScheme}");
    }
}
```

</details>

**Comparación de ejemplo:** la versión local llevó unas 2 horas (unirse, colores, cámara que encuadra a todos); la de red, unas 10 horas, la mayor parte en autoridad, validación y probar con latencia. Ninguna de esas partes existe en el local: todos comparten la misma simulación.

## Cómo se llega

1. Agregá el `PlayerInputManager` con el prefab
2. Probá con dos joysticks
3. Resolvé la cámara
4. Compará con el ejercicio anterior

## Errores frecuentes

* Todos los joysticks controlan al mismo jugador
* Cámara que sigue solo al primero
* Comparación sin datos

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| PlayerInputManager con unión por botón | 3 |
| Varios joysticks funcionando | 3 |
| Cámara compartida o dividida | 2 |
| Comparación de esfuerzo | 2 |
