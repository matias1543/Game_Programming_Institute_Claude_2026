# Resolución — Ejercicio 1: Guardia con percepción

[Ver consigna](../../../consignas/pr11/ej1.md)

**Percepción (pseudocódigo):**
```
puedeVer(jugador):
    hacia = jugador - ojos
    si |hacia| > distanciaVision: falso
    si dot(adelante, normalizar(hacia)) < cos(angulo/2): falso
    si Raycast(ojos, hacia, |hacia|, paredes) choca algo: falso
    verdadero
```
**Estados:** Patrulla → (ve) → Persecución → (pierde de vista) → BuscarUltimaPosicion → (llega y no ve nada durante N s) → Patrulla.

**Gizmos:** cono con `Gizmos.DrawLine` en los dos bordes, esfera en la última posición conocida, etiqueta del estado con `Handles.Label` (solo en el editor).
