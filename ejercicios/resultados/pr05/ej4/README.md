# Resolución — Ejercicio 4: Espacios de coordenadas

[Ver consigna](../../../consignas/pr05/ej4.md)

**Guía:**
* Boca del cañón: un `Transform` hijo vacío ubicado en la punta (`boca.position` ya está en mundo); o `arma.TransformPoint(offsetLocal)`
* Mouse: `Camera.main.ScreenToWorldPoint` (2D) o un **raycast** desde la cámara (`Camera.ScreenPointToRay`) contra el piso (3D)
* `TransformPoint` convierte un **punto** (aplica posición, rotación y escala); `TransformDirection` convierte una **dirección** (solo rotación)
