# Resolución — Ejercicio 2: Controlador de plataformas

[Ver consigna](../../../consignas/pr08/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Guía (sin el sistema completo):**
1. Parámetros: `velocidadMax`, `aceleracion`, `desaceleracion`, `controlAereo`, `alturaSalto`, `tiempoApice`, `multCaida`, `multCorte`, `tiempoCoyote`, `tiempoBuffer`
2. Derivar en `OnValidate`: `gravedad = 2 * altura / (t * t)`, `velInicial = 2 * altura / t`
3. Leer input en `Update`, guardar en variables; aplicar física en `FixedUpdate`
4. Temporizadores de coyote y buffer (ver el pseudocódigo de Game Design GD06, ej2)
5. Rigidbody2D con gravedad 0 y gravedad propia, o movimiento cinemático con raycasts (más control, más trabajo): **elegí y justificá**

**Pseudocódigo del paso de física:**
```
objetivo = input.x * velocidadMax
tasa = (input.x != 0 ? aceleracion : desaceleracion) * (enPiso ? 1 : controlAereo)
vel.x = MoveTowards(vel.x, objetivo, tasa * dt)
g = gravedad * (vel.y < 0 ? multCaida : (!mantieneSalto ? multCorte : 1))
vel.y -= g * dt
```

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using UnityEngine;

[RequireComponent(typeof(Rigidbody2D))]
public class ControladorPlataformas : MonoBehaviour
{
    [Header("Movimiento horizontal")]
    [SerializeField] private float velocidadMax = 8f;
    [SerializeField] private float aceleracion = 70f;
    [SerializeField] private float desaceleracion = 90f;
    [SerializeField, Range(0f, 1f)] private float controlAereo = 0.6f;

    [Header("Salto")]
    [SerializeField] private float alturaSalto = 3f;
    [SerializeField] private float tiempoApice = 0.4f;
    [SerializeField] private float multCaida = 1.5f;
    [SerializeField] private float multCorte = 2f;
    [SerializeField] private float tiempoCoyote = 0.1f;
    [SerializeField] private float tiempoBuffer = 0.12f;

    [Header("Piso")]
    [SerializeField] private LayerMask capaPiso;
    [SerializeField] private Vector2 tamanioSensor = new(0.8f, 0.1f);

    private Rigidbody2D rb;
    private EntradaJugador entrada;
    private float gravedad, velInicial;
    private float contadorCoyote, contadorBuffer;
    private bool enPiso;

    private void OnValidate()
    {
        gravedad = 2f * alturaSalto / (tiempoApice * tiempoApice);
        velInicial = 2f * alturaSalto / tiempoApice;
    }

    private void Awake()
    {
        rb = GetComponent<Rigidbody2D>();
        rb.gravityScale = 0f;              // gravedad propia
        entrada = GetComponent<EntradaJugador>();
        OnValidate();
    }

    private void Update()
    {
        // El input se lee en Update y se guarda; la física se aplica en FixedUpdate
        if (entrada.SaltoPresionado) contadorBuffer = tiempoBuffer;
    }

    private void FixedUpdate()
    {
        float dt = Time.fixedDeltaTime;
        enPiso = Physics2D.OverlapBox((Vector2)transform.position + Vector2.down * 0.5f, tamanioSensor, 0f, capaPiso);
        contadorCoyote = enPiso ? tiempoCoyote : contadorCoyote - dt;
        contadorBuffer -= dt;

        Vector2 vel = rb.linearVelocity;

        float objetivo = entrada.Movimiento.x * velocidadMax;
        float tasa = (Mathf.Abs(entrada.Movimiento.x) > 0.01f ? aceleracion : desaceleracion) * (enPiso ? 1f : controlAereo);
        vel.x = Mathf.MoveTowards(vel.x, objetivo, tasa * dt);

        if (contadorBuffer > 0f && contadorCoyote > 0f)
        {
            vel.y = velInicial;
            contadorBuffer = 0f;
            contadorCoyote = 0f;            // no saltar dos veces con el mismo coyote
        }

        float mult = vel.y < 0f ? multCaida : (!entrada.SaltoMantenido && vel.y > 0f ? multCorte : 1f);
        vel.y -= gravedad * mult * dt;

        rb.linearVelocity = vel;
    }

    private void OnDrawGizmosSelected()
    {
        Gizmos.color = enPiso ? Color.green : Color.red;
        Gizmos.DrawWireCube(transform.position + Vector3.down * 0.5f, tamanioSensor);
    }
}
```

</details>

**Decisión de ejemplo:** Rigidbody2D con gravedad propia, porque las colisiones con el escenario las resuelve el motor y alcanza para un plataformas sin pendientes. Un controlador cinemático con raycasts daría más control en pendientes y esquinas, a cambio de mucho más código. (`linearVelocity` es el nombre en Unity 6; en versiones anteriores es `velocity`.)

## Cómo se llega

1. Derivá gravedad y velocidad inicial de la altura y el tiempo (GD06)
2. Implementá primero solo el horizontal
3. Agregá el salto, después la caída y el corte
4. Agregá coyote y buffer al final y probalos de a uno

## Errores frecuentes

* Leer input en `FixedUpdate` (se pierden pulsaciones)
* Coyote que permite saltar dos veces
* Gravedad del Rigidbody sumada a la propia

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Aceleración y desaceleración | 2 |
| Salto por altura y tiempo | 2 |
| Caída y corte de salto | 2 |
| Coyote time e input buffering | 2 |
| Parámetros en el Inspector y decisión justificada | 2 |
