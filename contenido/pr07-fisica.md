# PR07 — Física y colisiones

> **Departamento:** Programación y Tecnología · **Profesor responsable:** Profesor de Matemática y Física · **Clases:** 3 · **Correlativas:** PR05, PR06
>
> **Objetivos de aprendizaje**
> * Entender cómo simula la física un motor (integración, pasos fijos, colisiones)
> * Elegir entre cuerpos dinámicos, cinemáticos y controladores de personaje
> * Usar colliders, triggers, capas y consultas físicas (raycasts)
>
> **Conocimientos previos:** PR05, PR06

## Clase 1 — Cómo simula la física un motor

* **Integración**: en cada paso, velocidad += aceleración · dt; posición += velocidad · dt
* **Paso fijo**: la física corre a intervalos constantes (`FixedUpdate`) para ser estable y reproducible; el renderizado puede ir a otra velocidad
* **Interpolación** del Rigidbody: suaviza el dibujo entre pasos de física (activar en el jugador si se ve "a saltos")
* **Detección de colisiones**: *broad phase* (descartar rápido lo que está lejos) y *narrow phase* (calcular el contacto exacto)
* **Túnel** (*tunneling*): un objeto muy rápido atraviesa una pared delgada entre dos pasos. Solución: detección **continua** (*Continuous* en el Rigidbody) o raycasts

## Clase 2 — Cuerpos y colliders

| Opción | Qué hace | Cuándo usarla |
|---|---|---|
| **Rigidbody dinámico** | Lo mueve la física (fuerzas, gravedad, choques) | Cajas, pelotas, ragdolls, vehículos |
| **Rigidbody cinemático** | Lo movés vos; empuja a otros pero no lo empujan | Plataformas móviles, puertas |
| **CharacterController** (3D) | Controlador de personaje sin física completa (`Move`), maneja escalones y pendientes | Personajes en primera o tercera persona con control preciso |
| **Solo collider** (estático) | No se mueve | Paredes, piso |

* En **Unity 6** la velocidad del Rigidbody es `linearVelocity` (antes `velocity`)
* **Mover un Rigidbody**: `AddForce` (fuerzas) o asignar `linearVelocity` (control directo); para cinemáticos, `MovePosition` / `MoveRotation` en `FixedUpdate`
* **Colliders**: primitivas (caja, esfera, cápsula) son baratas; `MeshCollider` es caro (usar versiones simplificadas)
* **Física 2D y 3D son sistemas separados** en Unity (`Rigidbody2D`, `Collider2D`, `Physics2D`)
* **Materiales físicos**: fricción y rebote

## Clase 3 — Triggers, capas y consultas

### Colisiones y triggers
* `OnCollisionEnter/Stay/Exit`: choques físicos (requiere al menos un Rigidbody)
* `OnTriggerEnter/Stay/Exit`: el collider marcado como *Is Trigger* detecta sin chocar (zonas, recolectables, detección de enemigos)

### Capas (layers) y matriz de colisiones
* Asignar capas (Jugador, Enemigo, Proyectil, Escenario) y definir en *Project Settings > Physics* **quién choca con quién**. Evita comparaciones innecesarias y bugs (proyectiles que chocan entre sí)

### Consultas físicas
```csharp
// ¿Hay piso debajo?
bool enElPiso = Physics.Raycast(transform.position, Vector3.down, out RaycastHit hit,
                                0.2f, capaPiso);
```
* `Raycast`, `SphereCast`, `BoxCast` (rayos con volumen), `OverlapSphere` (qué hay en un área)
* Versiones **NonAlloc** / con buffer para no generar basura en consultas frecuentes (`Physics.RaycastNonAlloc`, `Physics.OverlapSphereNonAlloc`)
* Usos: detectar piso, línea de visión, disparos instantáneos (*hitscan*), interacción con el mouse

## Ejemplos resueltos

### Ejemplo resuelto: el túnel en números
* Bala a 300 u/s, paso de física de 0,02 s → avanza **6 u por paso**
* Una pared de 0,5 u de espesor: en un paso la bala está antes y en el siguiente ya está 5,5 u detrás → nunca se superponen → **la atraviesa**
* Soluciones: detección continua (*Continuous Dynamic*), o un raycast desde la posición anterior a la nueva en cada paso

### Ejemplo en un juego
* Los juegos de disparos suelen resolver las balas rápidas como *hitscan* (un raycast instantáneo) y reservan los proyectiles físicos para lo que se ve viajar (granadas, flechas)

### Contraejemplo
* Mover un objeto con Rigidbody dinámico usando `transform.position`: la física no se entera del movimiento, atraviesa paredes y empuja de forma errática

## Errores frecuentes
* Mover un Rigidbody dinámico cambiando `transform.position` (la física y el transform se pelean)
* Collider sin Rigidbody esperando que lleguen `OnCollisionEnter`
* No usar capas y filtrar con `CompareTag` en cada colisión
* Objetos rápidos que atraviesan paredes
* Escalas no uniformes o gigantes (la física funciona mejor con objetos de tamaño "real", 1 unidad ≈ 1 metro)

## Actividades prácticas
* [Ejercicios de PR07](../ejercicios/consignas/pr07/README.md) · [Resoluciones](../ejercicios/resultados/pr07/README.md)

## Criterios de evaluación
* Tipo de cuerpo elegido y justificado
* Matriz de colisiones configurada
* Consultas físicas correctas y sin basura en código frecuente

## Bibliografía y material complementario
* [Unity Manual — Physics](https://docs.unity3d.com/Manual/PhysicsSection.html)
* Fiedler, G. — *Fix Your Timestep!* (artículo clásico sobre pasos fijos, [gafferongames.com](https://gafferongames.com/post/fix_your_timestep/))
* Libro: *Game Physics Engine Development* — Ian Millington (para profundizar)

## Autoevaluación
1. ¿Por qué la física corre a pasos fijos?
2. ¿Qué es el túnel y cómo se evita?
3. ¿Cuándo usarías un Rigidbody cinemático?
4. ¿Qué diferencia hay entre una colisión y un trigger?
5. ¿Para qué sirve la matriz de colisiones por capas?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Para que la simulación sea estable y dé el mismo resultado sin importar los fps: con pasos variables, un frame lento haría saltos grandes, y los objetos se atravesarían o explotarían.
2. Un objeto rápido avanza tanto en un paso que pasa de un lado al otro de un collider sin superponerse nunca. Se evita con detección continua, colliders más gruesos, velocidades menores o raycasts entre la posición anterior y la nueva.
3. Para algo que se mueve por código pero tiene que empujar a otros sin ser empujado: plataformas móviles, puertas, ascensores.
4. Una **colisión** produce una respuesta física (los objetos se empujan y no se atraviesan); un **trigger** solo avisa que hubo superposición, sin respuesta física (zonas, recolectables).
5. Para definir qué capas interactúan con cuáles (por ejemplo, que las balas del jugador no lo golpeen a él): evita errores y ahorra cálculos.

</details>
