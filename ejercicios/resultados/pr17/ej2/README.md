# Resolución — Ejercicio 2: Multijugador básico

[Ver consigna](../../../consignas/pr17/ej2.md)

**Guía:**
1. `NetworkManager` con *Unity Transport*; prefab del jugador con `NetworkObject`, `NetworkTransform` (o la variante autorizada por el dueño) y un `NetworkBehaviour` de movimiento que solo lee input si `IsOwner`
2. Monedas como `NetworkObject` generadas por el servidor
3. Al tocar una moneda: el cliente pide al servidor por RPC (`[Rpc(SendTo.Server)]`); el servidor **verifica la distancia**, suma el puntaje (`NetworkVariable<int>`) y hace `Despawn` de la moneda
4. Probar con *Multiplayer Play Mode* (varios jugadores en el editor) y la simulación de red del transporte (latencia y pérdida)

**Error frecuente:** sumar el puntaje en el cliente; o que dos clientes recojan la misma moneda (el servidor tiene que decidir quién llegó primero).
