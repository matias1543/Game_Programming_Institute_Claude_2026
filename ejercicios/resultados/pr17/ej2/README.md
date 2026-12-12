# Resolución — Ejercicio 2: Multijugador básico

[Ver consigna](../../../consignas/pr17/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Guía:**
1. `NetworkManager` con *Unity Transport*; prefab del jugador con `NetworkObject`, `NetworkTransform` (o la variante autorizada por el dueño) y un `NetworkBehaviour` de movimiento que solo lee input si `IsOwner`
2. Monedas como `NetworkObject` generadas por el servidor
3. Al tocar una moneda: el cliente pide al servidor por RPC (`[Rpc(SendTo.Server)]`); el servidor **verifica la distancia**, suma el puntaje (`NetworkVariable<int>`) y hace `Despawn` de la moneda
4. Probar con *Multiplayer Play Mode* (varios jugadores en el editor) y la simulación de red del transporte (latencia y pérdida)

**Error frecuente:** sumar el puntaje en el cliente; o que dos clientes recojan la misma moneda (el servidor tiene que decidir quién llegó primero).

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using Unity.Netcode;
using UnityEngine;

public class JugadorRed : NetworkBehaviour
{
    [SerializeField] private float velocidad = 5f;
    public NetworkVariable<int> Puntaje = new(0, NetworkVariableReadPermission.Everyone, NetworkVariableWritePermission.Server);

    private void Update()
    {
        if (!IsOwner) return;     // solo el dueño lee su input
        var dir = new Vector3(Input.GetAxisRaw("Horizontal"), 0f, Input.GetAxisRaw("Vertical"));
        transform.position += Vector3.ClampMagnitude(dir, 1f) * velocidad * Time.deltaTime;
        // con un NetworkTransform autorizado por el dueño, la posición se replica sola
    }

    private void OnTriggerEnter(Collider otro)
    {
        if (!IsOwner || !otro.TryGetComponent(out MonedaRed moneda)) return;
        PedirRecogerRpc(moneda.NetworkObjectId);
    }

    [Rpc(SendTo.Server)]
    private void PedirRecogerRpc(ulong idMoneda)
    {
        if (!NetworkManager.SpawnManager.SpawnedObjects.TryGetValue(idMoneda, out var obj)) return;   // ya la recogió otro
        if (Vector3.Distance(obj.transform.position, transform.position) > 2f) return;              // validación: está cerca
        Puntaje.Value += 1;
        obj.Despawn();             // el primero que llega al servidor se la lleva
    }
}

public class MonedaRed : NetworkBehaviour { }

public class GeneradorMonedas : NetworkBehaviour
{
    [SerializeField] private NetworkObject prefabMoneda;
    [SerializeField] private int cantidad = 10;

    public override void OnNetworkSpawn()
    {
        if (!IsServer) return;     // solo el servidor genera monedas
        for (int i = 0; i < cantidad; i++)
        {
            var m = Instantiate(prefabMoneda, new Vector3(Random.Range(-8f, 8f), 0.5f, Random.Range(-8f, 8f)), Quaternion.identity);
            m.Spawn();
        }
    }
}
```

</details>

## Cómo se llega

1. Conectá host y cliente con un cubo que se mueve
2. Generá monedas en el servidor
3. Pedí la recolección por RPC y validala
4. Probá con latencia simulada

## Errores frecuentes

* Sumar puntaje en el cliente
* Que dos jugadores recojan la misma moneda
* Leer input en todos los jugadores, no solo en el dueño

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Host y jugadores conectados | 2 |
| Movimiento solo del dueño | 2 |
| Monedas generadas por el servidor | 2 |
| Recolección validada en el servidor | 3 |
| Probado con latencia simulada | 1 |
