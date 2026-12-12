# Resolución — Ejercicio 4: Independencia del framerate

[Ver consigna](../../../consignas/pr06/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Resultado esperado:** sin `deltaTime`, a 144 fps el cubo avanza ≈ 4,8 veces más que a 30 fps en el mismo tiempo; con `deltaTime`, avanzan lo mismo (con pequeñas diferencias por redondeo).

**Nota:** `Application.targetFrameRate` puede ser ignorado si la sincronización vertical (*VSync*) está activa: desactivarla en *Quality* para la prueba.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using UnityEngine;

public class PruebaDeltaTime : MonoBehaviour
{
    [SerializeField] private int fpsObjetivo = 30;
    [SerializeField] private bool usarDeltaTime = true;
    [SerializeField] private float velocidad = 2f;      // unidades por segundo (o por frame si no se usa deltaTime)

    private float inicioX;

    private void Start()
    {
        QualitySettings.vSyncCount = 0;                 // si no, targetFrameRate se ignora
        Application.targetFrameRate = fpsObjetivo;
        inicioX = transform.position.x;
    }

    private void Update()
    {
        float paso = usarDeltaTime ? velocidad * Time.deltaTime : velocidad * 0.01f;
        transform.position += Vector3.right * paso;

        if (Time.time >= 5f)
        {
            Debug.Log($"{fpsObjetivo} fps, deltaTime = {usarDeltaTime}: avanzó {transform.position.x - inicioX:F2} u");
            enabled = false;
        }
    }
}
```

</details>

**Tabla de resultados de ejemplo** (velocidad 2; sin deltaTime se avanza 0,02 u por frame):

| Framerate | Sin deltaTime | Con deltaTime |
|---|---|---|
| 30 fps | ≈ 3,0 u (150 frames × 0,02) | ≈ 10,0 u |
| 144 fps | ≈ 14,4 u (720 frames × 0,02) | ≈ 10,0 u |

14,4 / 3,0 = **4,8 veces** más, igual a 144 / 30.

## Cómo se llega

1. Desactivá VSync
2. Fijá el framerate y medí 5 segundos
3. Repetí con y sin `deltaTime`
4. Anotá los resultados en una tabla

## Errores frecuentes

* Medir en el editor con VSync activo
* Medir tiempos distintos en cada prueba
* No explicar la relación 144 / 30

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Prueba con los dos framerates | 3 |
| Medición con y sin deltaTime | 3 |
| VSync desactivado | 2 |
| Conclusión documentada | 2 |
