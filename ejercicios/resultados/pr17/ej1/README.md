# Resolución — Ejercicio 1: Conceptos

[Ver consigna](../../../consignas/pr17/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Ejemplo de respuesta:**
* **Topología**: host (listen server) con Relay para conectar sin servidores propios
* **Autoridad**: movimiento → el **dueño** (cliente) con validación básica del servidor (velocidad máxima) para que se sienta inmediato; vida, disparos y botín → **servidor**
* **Sincronización**: posición ~20 veces por segundo con interpolación; vida y botín por `NetworkVariable` (solo cuando cambian)
* **Latencia propia**: predicción del lado del cliente para el movimiento; para los disparos, efecto visual inmediato y daño confirmado por el servidor

### Respuesta de referencia

La respuesta de ejemplo de la sección anterior está completa. Una alternativa igual de válida: **servidor dedicado** si el juego tiene ranking competitivo o economía con dinero real (el host podría hacer trampa). Lo importante es que cada decisión diga **qué problema evita**: autoridad del servidor sobre el botín → evita duplicar objetos; predicción del movimiento → evita que el propio personaje responda con 100 ms de retraso.

## Cómo se llega

1. Listá qué puede salir mal si un cliente hace trampa
2. Decidí la autoridad de cada cosa según eso
3. Elegí la frecuencia según cuánto cambia cada dato
4. Elegí la técnica para que el propio jugador no sienta la latencia

## Errores frecuentes

* Todo con autoridad del cliente
* Sincronizar la vida cada frame
* No mencionar la latencia propia

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Topología justificada | 2 |
| Autoridad de los 4 elementos | 3 |
| Qué se sincroniza y cada cuánto | 3 |
| Técnica para la latencia propia | 2 |
