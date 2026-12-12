# Resolución — Ejercicio 3: Cámara

[Ver consigna](../../../consignas/pr08/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Guía de la cámara propia (en `LateUpdate`):**
```
objetivo = posición del jugador + dirección del movimiento * anticipación
si el objetivo está dentro de la zona muerta respecto de la cámara: no mover en ese eje
posición = suavizado exponencial hacia el objetivo (PR05)
limitar la posición a los bordes del nivel (considerando la mitad del tamaño de la cámara)
```
**Con Cinemachine:** *Position Composer* (zona muerta, *lookahead*, *damping*) + *Confiner 2D* para los límites. El resultado suele ser igual o mejor en mucho menos tiempo: programarla a mano sirve para entender, usar Cinemachine es una decisión profesional válida.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using UnityEngine;

public class CamaraSeguimiento2D : MonoBehaviour
{
    [SerializeField] private Transform objetivo;
    [SerializeField] private Rigidbody2D cuerpoObjetivo;
    [SerializeField] private float suavidad = 6f;            // mayor = sigue más rápido
    [SerializeField] private Vector2 zonaMuerta = new(1.5f, 1f);
    [SerializeField] private float anticipacion = 2f;
    [SerializeField] private Rect limitesNivel = new(-20f, -5f, 60f, 20f);

    private Camera cam;
    private Vector3 foco;

    private void Awake()
    {
        cam = GetComponent<Camera>();
        foco = transform.position;
    }

    private void LateUpdate()
    {
        Vector2 deseado = (Vector2)objetivo.position + new Vector2(Mathf.Sign(cuerpoObjetivo.linearVelocity.x) * anticipacion, 0f);
        if (Mathf.Abs(cuerpoObjetivo.linearVelocity.x) < 0.1f) deseado.x = objetivo.position.x;

        // Zona muerta: solo se mueve el foco cuando el objetivo sale del rectángulo
        Vector2 dif = deseado - (Vector2)foco;
        if (Mathf.Abs(dif.x) > zonaMuerta.x) foco.x = deseado.x - Mathf.Sign(dif.x) * zonaMuerta.x;
        if (Mathf.Abs(dif.y) > zonaMuerta.y) foco.y = deseado.y - Mathf.Sign(dif.y) * zonaMuerta.y;

        // Suavizado independiente del framerate (PR05)
        float t = 1f - Mathf.Exp(-suavidad * Time.deltaTime);
        Vector3 pos = Vector3.Lerp(transform.position, new Vector3(foco.x, foco.y, transform.position.z), t);

        // Límites: considerar la mitad del tamaño visible
        float altoMedio = cam.orthographicSize;
        float anchoMedio = altoMedio * cam.aspect;
        pos.x = Mathf.Clamp(pos.x, limitesNivel.xMin + anchoMedio, limitesNivel.xMax - anchoMedio);
        pos.y = Mathf.Clamp(pos.y, limitesNivel.yMin + altoMedio, limitesNivel.yMax - altoMedio);
        transform.position = pos;
    }
}
```

</details>

**Comparación de ejemplo:** la cámara propia llevó unas 2 horas y 50 líneas; con Cinemachine (*Position Composer* + *Confiner 2D*) se configuró en 15 minutos y además ofrece *damping* por eje. Lo propio sirve para entender; en un proyecto real se usaría Cinemachine.

## Cómo se llega

1. Empezá por seguir sin suavizado en `LateUpdate`
2. Agregá el suavizado exponencial
3. Agregá la zona muerta, la anticipación y los límites de a uno
4. Hacé la versión con Cinemachine y medí el tiempo de cada una

## Errores frecuentes

* Seguir en `Update` (tiembla)
* Límites sin considerar el tamaño de la cámara
* Comparar sin medir

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Suavizado independiente del framerate | 2 |
| Zona muerta | 2 |
| Anticipación | 2 |
| Límites del nivel | 2 |
| Comparación con Cinemachine | 2 |
