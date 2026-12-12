# Resolución — Ejercicio 3: Prefabs y spawner

[Ver consigna](../../../consignas/pr06/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Guía:**
* `[SerializeField] private Moneda prefab;` y `Instantiate(prefab, posicion, Quaternion.identity)`
* Contar las monedas activas (lista o contador que se decrementa con un evento al recogerlas), no buscarlas con `Find`
* Variante: *Create > Prefab Variant* desde el prefab base; cambiar material y valor

**Decisión a justificar:** ¿corrutina, `Awaitable` o temporizador en `Update`? Las tres sirven; elegí la más clara para vos.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using UnityEngine;

public class Moneda : MonoBehaviour
{
    [SerializeField] private int valor = 1;
    public event System.Action<Moneda> OnRecogida;
    public int Valor => valor;

    private void OnTriggerEnter(Collider otro)
    {
        if (!otro.CompareTag("Player")) return;
        OnRecogida?.Invoke(this);
        Destroy(gameObject);
    }
}

public class SpawnerMonedas : MonoBehaviour
{
    [SerializeField] private Moneda prefab;
    [SerializeField] private float intervalo = 2f;
    [SerializeField] private int maximo = 10;
    [SerializeField] private Vector3 tamanioZona = new(10f, 0f, 10f);

    private int activas;
    private float temporizador;

    private void Update()
    {
        temporizador += Time.deltaTime;
        if (temporizador < intervalo || activas >= maximo) return;
        temporizador = 0f;

        Vector3 local = new(Random.Range(-0.5f, 0.5f) * tamanioZona.x, 0f,
                            Random.Range(-0.5f, 0.5f) * tamanioZona.z);
        Moneda m = Instantiate(prefab, transform.position + local, Quaternion.identity);
        activas++;
        m.OnRecogida += _ => activas--;
    }

    private void OnDrawGizmosSelected() => Gizmos.DrawWireCube(transform.position, tamanioZona);
}
```

</details>

**Variante dorada:** clic derecho en el prefab → *Create > Prefab Variant*; en la variante, cambiar el material a dorado y `valor` a 5. Si después cambiás la velocidad de giro en el prefab base, la variante la hereda.

## Cómo se llega

1. Hacé el prefab de moneda con el rotador
2. Programá el spawner con un temporizador
3. Llevá la cuenta de monedas activas con un evento
4. Creá la variante desde el prefab base

## Errores frecuentes

* Buscar las monedas con `Find` cada frame
* Duplicar el prefab en lugar de crear una variante
* No respetar el máximo

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Prefab de moneda que gira | 2 |
| Spawner cada 2 s con máximo 10 | 3 |
| Conteo de activas sin Find | 2 |
| Variante de prefab | 2 |
| Decisión del temporizador justificada | 1 |
