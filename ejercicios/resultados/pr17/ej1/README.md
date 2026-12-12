# Resolución — Ejercicio 1: Conceptos

[Ver consigna](../../../consignas/pr17/ej1.md)

**Ejemplo de respuesta:**
* **Topología**: host (listen server) con Relay para conectar sin servidores propios
* **Autoridad**: movimiento → el **dueño** (cliente) con validación básica del servidor (velocidad máxima) para que se sienta inmediato; vida, disparos y botín → **servidor**
* **Sincronización**: posición ~20 veces por segundo con interpolación; vida y botín por `NetworkVariable` (solo cuando cambian)
* **Latencia propia**: predicción del lado del cliente para el movimiento; para los disparos, efecto visual inmediato y daño confirmado por el servidor
