# Resolución — Ejercicio 2: Capas y triggers

[Ver consigna](../../../consignas/pr07/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Matriz esperada (✓ = colisionan):**

| | Jugador | Enemigo | ProyJugador | ProyEnemigo | Escenario |
|---|---|---|---|---|---|
| **Jugador** | — | ✓ | ✗ | ✓ | ✓ |
| **Enemigo** | | ✗ | ✓ | ✗ | ✓ |
| **ProyJugador** | | | ✗ | ✗ | ✓ |
| **ProyEnemigo** | | | | ✗ | ✓ |

* La zona trigger en una capa propia (o con la máscara configurada) que solo colisione con Jugador

### Respuesta de referencia

**Pasos en Unity:**
1. *Project Settings > Tags and Layers*: crear las capas Jugador, Enemigo, ProyectilJugador, ProyectilEnemigo, Escenario y ZonaJugador
2. *Project Settings > Physics > Layer Collision Matrix*: marcar según la tabla de arriba; para ZonaJugador, dejar marcada **solo** la casilla con Jugador
3. Asignar la capa a cada prefab (y a sus hijos con collider: Unity pregunta si cambiar los hijos)
4. Verificar: disparar contra uno mismo, poner 10 enemigos juntos y entrar a la zona con un enemigo (no debe activarse)

**Código de la zona** (la matriz ya filtra, el `CompareTag` es una segunda defensa):
```csharp
private void OnTriggerEnter(Collider otro)
{
    if (otro.CompareTag("Player")) Debug.Log("Entró el jugador");
}
```

## Cómo se llega

1. Hacé la tabla en papel con las 3 reglas
2. Creá las capas y asignalas a los prefabs y sus hijos
3. Configurá la matriz
4. Probá cada regla en la escena

## Errores frecuentes

* Olvidar los hijos con collider
* Desactivar jugador–proyectil enemigo
* Filtrar todo con `CompareTag` en lugar de la matriz

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Capas creadas y asignadas | 2 |
| Matriz que cumple las 3 reglas | 4 |
| Zona trigger solo con el jugador | 2 |
| Verificación de cada regla | 2 |
