# PR17 — Networking y multiplayer

> **Departamento:** Programación y Tecnología · **Profesor responsable:** Profesor de Programación de Videojuegos (área de networking) · **Clases:** 4 · **Correlativas:** PR10
>
> **Objetivos de aprendizaje**
> * Entender los problemas del multijugador: latencia, pérdida de paquetes, autoridad, trampas
> * Conocer las topologías y modelos de sincronización
> * Implementar un multijugador básico con Netcode for GameObjects
> * Estimar con realismo el costo de agregar multijugador a un proyecto
>
> **Conocimientos previos:** PR10
>
> **Nota del departamento:** el multijugador en línea multiplica la complejidad de un proyecto. Para un primer juego independiente, el **multijugador local** (misma pantalla) es una alternativa mucho más barata

## Clase 1 — Problemas y conceptos

* **Latencia** (*ping*): el tiempo que tarda un mensaje en ir y volver. Siempre existe
* **Jitter**: variación de la latencia
* **Pérdida de paquetes**: algunos mensajes no llegan
* **Ancho de banda**: cuántos datos se pueden mandar
* **Autoridad**: quién decide la verdad del estado (¿dónde está el jugador? ¿le pegó la bala?)
* **Nunca confiar en el cliente**: si el cliente decide cuánto daño hace, alguien va a hacer trampa
* **Protocolos**: TCP (confiable y ordenado, más lento) y UDP (rápido, sin garantías). Los juegos en tiempo real usan UDP con capas propias de confiabilidad para lo que la necesita

## Clase 2 — Topologías y modelos

| Topología | Descripción | Ventajas | Desventajas |
|---|---|---|---|
| **Cliente-servidor dedicado** | Un servidor autoritativo; los jugadores son clientes | Justo, resistente a trampas | Costo de servidores |
| **Host (listen server)** | Un jugador es servidor y cliente a la vez | Sin servidores propios | El host tiene ventaja; si se va, termina la partida |
| **Peer-to-peer** | Todos se comunican con todos | Sin servidor | Difícil de sincronizar y de proteger |

| Modelo de sincronización | Cómo funciona | Típico en |
|---|---|---|
| **Replicación de estado** | El servidor envía el estado de los objetos | Acción, la mayoría de los juegos |
| **Lockstep determinista** | Todos envían solo sus inputs y simulan igual | Estrategia en tiempo real, juegos de pelea (con *rollback*) |

### Técnicas para ocultar la latencia
* **Predicción del lado del cliente**: el jugador ve su movimiento al instante y el servidor corrige si hace falta (*reconciliación*)
* **Interpolación**: los otros jugadores se muestran un poco en el pasado, suavizando entre estados recibidos
* **Compensación de latencia**: el servidor "rebobina" para validar disparos según lo que veía el jugador
* **Rollback** (juegos de pelea): simular con el input predicho y volver atrás si llega uno distinto

## Clase 3 — Netcode for GameObjects

* **Netcode for GameObjects (NGO)**: solución oficial de Unity para multijugador cliente-servidor/host
* Conceptos:
  * `NetworkManager`: inicia como host, servidor o cliente
  * `NetworkObject`: componente que hace a un objeto "de red"
  * `NetworkBehaviour`: scripts con lógica de red (`IsServer`, `IsOwner`, `IsClient`)
  * `NetworkVariable<T>`: estado sincronizado automáticamente
  * **RPCs**: llamadas remotas (por ejemplo, el cliente pide al servidor "quiero disparar")
```csharp
using Unity.Netcode;
using UnityEngine;

public class VidaRed : NetworkBehaviour
{
    // Solo el servidor la modifica; todos la leen
    public NetworkVariable<int> Vida = new(100);

    [Rpc(SendTo.Server)]
    public void PedirCurarRpc()
    {
        // El servidor valida antes de aplicar
        if (Vida.Value < 100) Vida.Value = Mathf.Min(100, Vida.Value + 10);
    }
}
```
* Servicios para conectar jugadores sin servidor propio: **Unity Gaming Services** (Relay, Lobby), Steam (Steamworks)
* Alternativas de la comunidad: Mirror, Fish-Networking, Photon (servicio comercial)
* **La API cambia entre versiones**: verificar la documentación de la versión de NGO instalada

## Clase 4 — Diseño y alcance

* **El multijugador condiciona todo**: el diseño, la arquitectura, el testing (hay que probar con varios clientes y con latencia simulada) y el presupuesto
* **Herramientas de prueba**: varios clientes locales (*Multiplayer Play Mode* en Unity 6), simulación de latencia y pérdida
* Juegos cooperativos para 2–4 jugadores con host son el punto de entrada más realista para un equipo chico
* Seguridad mínima: validar en el servidor todo lo que importa

## Ejemplos resueltos

### Ejemplo resuelto: por qué el servidor decide
* Cliente: "recogí la moneda 14"
* Servidor: ¿existe la moneda 14? ¿el jugador está a menos de 2 u? ¿no la recogió otro antes? → sí → suma el puntaje y la elimina para todos
* Si el cliente decidiera solo, un programa modificado podría mandar "recogí todas las monedas" en un frame

### Ejemplo en un juego
* Los juegos de pelea en línea modernos suelen usar *rollback*: cada jugador simula el input propio al instante y, si el input del rival llega tarde, se corrige el pasado y se vuelve a simular. Funciona porque la simulación es determinista y chica

### Contraejemplo
* Sincronizar la posición de 50 enemigos cada frame a 60 fps cuando la mayoría está quieta: tráfico desperdiciado

## Errores frecuentes
* Agregar multijugador "al final" a un juego pensado para un jugador
* Confiar en el cliente
* Sincronizar todo (ancho de banda) o casi nada (desincronizaciones)
* Probar solo en la misma computadora sin latencia simulada

## Actividades prácticas
* [Ejercicios de PR17](../ejercicios/consignas/pr17/README.md) · [Resoluciones](../ejercicios/resultados/pr17/README.md)

## Criterios de evaluación
* Comprensión de latencia, autoridad y sincronización
* Implementación con autoridad en el servidor y validación
* Pruebas con varios clientes y latencia simulada

## Bibliografía y material complementario
* [Unity — Netcode for GameObjects](https://docs-multiplayer.unity3d.com/)
* [Gabriel Gambetta — Fast-Paced Multiplayer](https://www.gabrielgambetta.com/client-server-game-architecture.html) (predicción, reconciliación, interpolación)
* [Gaffer On Games — artículos de networking](https://gafferongames.com/)
* Libro: *Multiplayer Game Programming* — Joshua Glazer y Sanjay Madhav
* Bernier, Y. — *Latency Compensating Methods in Client/Server In-game Protocol Design and Optimization* (Valve, 2001)

## Autoevaluación
1. ¿Por qué no se puede confiar en el cliente?
2. ¿Qué diferencia hay entre un servidor dedicado y un host?
3. ¿Qué es la predicción del lado del cliente?
4. ¿Por qué los juegos de pelea usan rollback?
5. ¿Por qué conviene empezar por multijugador local?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Porque el cliente corre en la máquina del jugador y puede ser modificado: cualquier decisión importante (daño, botín, puntaje) que tome el cliente se puede falsificar.
2. Un **servidor dedicado** corre solo la simulación, sin jugador, en una máquina aparte. Un **host** es un jugador que además hace de servidor: más barato, pero tiene ventaja de latencia y depende de su conexión.
3. El cliente aplica su propio input al instante sin esperar al servidor; cuando llega la respuesta del servidor, corrige si hubo diferencia. Así el propio personaje responde sin demora.
4. Porque los juegos de pelea dependen de reacciones de pocos frames: esperar el input del rival (delay) se siente lento. Con rollback se juega sin demora y se corrige el pasado cuando llega el input real.
5. Porque tiene los mismos desafíos de diseño (varios jugadores, cámara, UI) sin los problemas de red (latencia, autoridad, sincronización), y se hace en mucho menos tiempo.

</details>
