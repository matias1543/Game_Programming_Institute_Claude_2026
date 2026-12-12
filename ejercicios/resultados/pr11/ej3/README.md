# Resolución — Ejercicio 3: Steering

[Ver consigna](../../../consignas/pr11/ej3.md)

**Fórmulas (por agente, cada frame):**
* **Seek**: deseada = normalizar(objetivo − pos) · velMax; fuerza = deseada − vel
* **Arrive**: como seek, pero dentro de un radio de frenado la velocidad deseada baja proporcionalmente a la distancia
* **Flee**: seek al revés
* **Flocking**: separación (alejarse de vecinos muy cercanos), alineación (promedio de velocidades de los vecinos), cohesión (seek al centro de los vecinos); suma ponderada

**Rendimiento:** con 30 agentes, comparar todos con todos está bien; con 1.000, hace falta partición espacial (PR03, PR15).
