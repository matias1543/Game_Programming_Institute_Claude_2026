# Resolución — Ejercicio 5: Object pool

[Ver consigna](../../../consignas/pr09/ej5.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Resultado esperado en el Profiler:** con `Instantiate`/`Destroy`, asignaciones de memoria en cada disparo y picos periódicos del GC; con el pool, casi 0 bytes asignados por frame después de calentar el pool.

**Detalle:** la bala tiene que **reiniciar** su estado al salir del pool (velocidad, tiempo de vida, trail) y devolverse con `Release` una sola vez (devolverla dos veces lanza una excepción en el pool de Unity con la verificación activada).

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using UnityEngine;
using UnityEngine.Pool;

public class ArmaConPool : MonoBehaviour
{
    [SerializeField] private BalaPool prefab;
    [SerializeField] private Transform boca;
    [SerializeField] private float disparosPorSegundo = 20f;

    private ObjectPool<BalaPool> pool;
    private float proximo;

    private void Awake()
    {
        pool = new ObjectPool<BalaPool>(
            createFunc: () => { var b = Instantiate(prefab); b.Pool = pool; return b; },
            actionOnGet: b => b.gameObject.SetActive(true),
            actionOnRelease: b => b.gameObject.SetActive(false),
            actionOnDestroy: b => Destroy(b.gameObject),
            collectionCheck: true,      // detecta devolver dos veces (solo en el editor)
            defaultCapacity: 40,
            maxSize: 100);
    }

    private void Update()
    {
        if (!Input.GetMouseButton(0) || Time.time < proximo) return;
        proximo = Time.time + 1f / disparosPorSegundo;
        BalaPool b = pool.Get();
        b.Reiniciar(boca.position, boca.forward);
    }
}

public class BalaPool : MonoBehaviour
{
    [SerializeField] private float velocidad = 30f, vidaUtil = 2f;
    public IObjectPool<BalaPool> Pool { get; set; }
    private Vector3 direccion;
    private float tiempo;
    private bool devuelta;

    public void Reiniciar(Vector3 pos, Vector3 dir)
    {
        transform.SetPositionAndRotation(pos, Quaternion.LookRotation(dir));
        direccion = dir;
        tiempo = 0f;
        devuelta = false;
        if (TryGetComponent(out TrailRenderer t)) t.Clear();
    }

    private void Update()
    {
        transform.position += direccion * velocidad * Time.deltaTime;
        tiempo += Time.deltaTime;
        if (tiempo >= vidaUtil) Devolver();
    }

    private void OnTriggerEnter(Collider otro) => Devolver();

    private void Devolver()
    {
        if (devuelta) return;       // nunca devolver dos veces
        devuelta = true;
        Pool.Release(this);
    }
}
```

</details>

**Ejemplo de medición** (los números dependen de la máquina; lo importante es la diferencia): con `Instantiate`/`Destroy`, ≈ 1–2 KB de *GC Alloc* por disparo y un pico de GC cada pocos segundos; con el pool, 0 B por frame después de los primeros disparos. (El input con `Input.GetMouseButton` es para simplificar la prueba; en el proyecto se usa el componente de input de PR08.)

## Cómo se llega

1. Hacé primero la versión con `Instantiate` y medí
2. Creá el pool con sus 4 funciones
3. Reiniciá el estado de la bala al sacarla
4. Medí de nuevo y compará

## Errores frecuentes

* No reiniciar la bala (aparece con la velocidad vieja o el trail)
* Devolver dos veces
* Medir en el editor con otras cosas corriendo

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Pool con ObjectPool<T> | 3 |
| Bala que se reinicia y se devuelve una vez | 3 |
| Medición comparada en el Profiler | 3 |
| Conclusión | 1 |
