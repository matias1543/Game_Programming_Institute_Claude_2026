# Resolución — Ejercicio 1: Tipos de cuerpo

[Ver consigna](../../../consignas/pr07/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Justificación esperada:** caja dinámica (la mueve la física); plataforma cinemática con `MovePosition` en `FixedUpdate` (empuja pero no la empujan); personaje con `CharacterController` (control preciso, escalones); paredes estáticas (sin Rigidbody).

**Error típico:** el personaje no se mueve con la plataforma → hay que sumar el desplazamiento de la plataforma al personaje (o emparentarlo mientras está encima, con cuidado con la escala).

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using UnityEngine;

// Plataforma cinemática: se mueve con MovePosition en FixedUpdate
[RequireComponent(typeof(Rigidbody))]
public class PlataformaMovil : MonoBehaviour
{
    [SerializeField] private Vector3 desplazamiento = new(4f, 0f, 0f);
    [SerializeField] private float periodo = 4f;
    private Rigidbody rb;
    private Vector3 inicio;
    public Vector3 Delta { get; private set; }

    private void Awake()
    {
        rb = GetComponent<Rigidbody>();
        rb.isKinematic = true;
        inicio = rb.position;
    }

    private void FixedUpdate()
    {
        float t = (Mathf.Sin(Time.fixedTime * 2f * Mathf.PI / periodo) + 1f) * 0.5f;
        Vector3 nueva = inicio + desplazamiento * t;
        Delta = nueva - rb.position;
        rb.MovePosition(nueva);
    }
}

// En el personaje con CharacterController: sumar el delta de la plataforma que pisa
[RequireComponent(typeof(CharacterController))]
public class PersonajeSobrePlataforma : MonoBehaviour
{
    private CharacterController cc;
    private PlataformaMovil plataforma;

    private void Awake() => cc = GetComponent<CharacterController>();

    private void OnControllerColliderHit(ControllerColliderHit hit)
    {
        plataforma = hit.normal.y > 0.7f ? hit.collider.GetComponent<PlataformaMovil>() : null;
    }

    private void Update()
    {
        if (plataforma != null) cc.Move(plataforma.Delta);
        // ... resto del movimiento del jugador
    }
}
```

</details>

**Justificación:** la caja es dinámica porque queremos que la física la empuje y la haga caer; la plataforma es cinemática porque su recorrido lo define el diseño y tiene que empujar sin ser empujada; el personaje usa `CharacterController` para tener control preciso, escalones y pendientes; las paredes son estáticas porque nunca se mueven (sin Rigidbody, la física las optimiza).

## Cómo se llega

1. Listá cada objeto y preguntá: ¿lo mueve la física, el código o nadie?
2. Configurá el Rigidbody (o su ausencia) en cada uno
3. Mové la plataforma en `FixedUpdate` con `MovePosition`
4. Probá el personaje sobre la plataforma

## Errores frecuentes

* Mover la plataforma con `transform.position` (atraviesa cosas)
* Poner Rigidbody a las paredes
* El personaje se queda quieto mientras la plataforma se mueve

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Los 4 tipos configurados | 3 |
| Justificación de cada tipo | 3 |
| Plataforma con MovePosition en FixedUpdate | 2 |
| El personaje acompaña a la plataforma | 2 |
