# Resolución — Ejercicio 3: Cámara

[Ver consigna](../../../consignas/pr08/ej3.md)

**Guía de la cámara propia (en `LateUpdate`):**
```
objetivo = posición del jugador + dirección del movimiento * anticipación
si el objetivo está dentro de la zona muerta respecto de la cámara: no mover en ese eje
posición = suavizado exponencial hacia el objetivo (PR05)
limitar la posición a los bordes del nivel (considerando la mitad del tamaño de la cámara)
```
**Con Cinemachine:** *Position Composer* (zona muerta, *lookahead*, *damping*) + *Confiner 2D* para los límites. El resultado suele ser igual o mejor en mucho menos tiempo: programarla a mano sirve para entender, usar Cinemachine es una decisión profesional válida.
