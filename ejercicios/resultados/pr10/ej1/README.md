# Resolución — Ejercicio 1: Interacción

[Ver consigna](../../../consignas/pr10/ej1.md)

**Pseudocódigo del detector (en el jugador):**
```
cada frame:
    candidatos = OverlapSphere(posición, radio, capaInteractuable)
    elegido = el candidato con IInteractuable más cercano (o más alineado con la mirada)
    mostrar u ocultar el aviso con elegido.TextoAyuda
    si se presionó Interactuar y hay elegido: elegido.Interactuar(this)
```
**Decisión:** `OverlapSphere` con buffer (sin basura) o lista mantenida con triggers (`OnTriggerEnter/Exit`). Las dos sirven; la de triggers evita consultar cada frame.
