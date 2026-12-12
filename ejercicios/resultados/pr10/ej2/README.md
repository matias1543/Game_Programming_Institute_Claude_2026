# Resolución — Ejercicio 2: Vida y combate

[Ver consigna](../../../consignas/pr10/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Estructura sugerida:**
```csharp
public readonly struct DatosDanio
{
    public readonly int Cantidad;
    public readonly Vector3 Punto;
    public readonly Vector3 Empuje;
    public readonly GameObject Origen;

    public DatosDanio(int cantidad, Vector3 punto, Vector3 empuje, GameObject origen)
    {
        Cantidad = cantidad; Punto = punto; Empuje = empuje; Origen = origen;
    }
}
```
* El ataque (ScriptableObject) define daño, `inicio`, `duracionActiva`, `recuperacion`, empuje
* Durante la ventana activa: `OverlapBox` en la posición de la hitbox; un `HashSet<Vida>` de golpeados en este ataque, que se vacía al empezar el siguiente

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using System.Collections.Generic;
using UnityEngine;

[CreateAssetMenu(menuName = "Juego/Datos de ataque")]
public class DatosAtaque : ScriptableObject
{
    public int danio = 10;
    public float startup = 0.15f, activo = 0.1f, recovery = 0.3f;
    public float knockback = 5f;
}

public class AtaqueCuerpoACuerpo : MonoBehaviour
{
    [SerializeField] private DatosAtaque datos;
    [SerializeField] private Collider hitbox;          // trigger, desactivado por defecto
    private readonly HashSet<Vida> golpeados = new();
    private bool atacando;

    public void Atacar()
    {
        if (!atacando) StartCoroutine(Secuencia());
    }

    private System.Collections.IEnumerator Secuencia()
    {
        atacando = true;
        golpeados.Clear();
        yield return new WaitForSeconds(datos.startup);
        hitbox.enabled = true;
        yield return new WaitForSeconds(datos.activo);
        hitbox.enabled = false;
        yield return new WaitForSeconds(datos.recovery);
        atacando = false;
    }

    private void OnTriggerEnter(Collider otro)
    {
        if (!otro.TryGetComponent(out Vida vida) || !golpeados.Add(vida)) return;   // Add devuelve false si ya estaba
        Vector3 dir = (otro.transform.position - transform.position).normalized;
        vida.RecibirDanio(new DatosDanio(datos.danio, otro.ClosestPoint(transform.position), dir * datos.knockback));
    }
}
```

</details>

**Vida con invulnerabilidad:** al recibir daño guarda `invulnerableHasta = Time.time + duracion` y en `RecibirDanio` ignora el golpe si `Time.time < invulnerableHasta`. El script del hitbox tiene que estar en el mismo objeto que el collider trigger (o en un padre con Rigidbody) para recibir `OnTriggerEnter`.

## Cómo se llega

1. Hacé `Vida` con eventos e invulnerabilidad
2. Definí el ataque como datos
3. Activá el hitbox solo en los frames activos
4. Guardá a quién ya golpeaste en ese ataque

## Errores frecuentes

* Hitbox siempre activa
* Golpear varias veces al mismo objetivo con un ataque
* Tiempos escritos en el código

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Vida con eventos e invulnerabilidad | 3 |
| Hitbox activa solo en los frames activos | 3 |
| Ataque definido por datos | 2 |
| No golpea dos veces al mismo objetivo | 2 |
