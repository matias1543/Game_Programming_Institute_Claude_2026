# Resolución — Ejercicio 1: Pipeline

[Ver consigna](../../../consignas/pr13/ej1.md)

**Diagrama esperado:** vértices del modelo (espacio de objeto) → matriz de modelo (mundo) → matriz de vista (cámara) → matriz de proyección (recorte) → rasterización → fragment shader → profundidad y mezcla → imagen.

**Frame Debugger:** para cada draw call, anotar qué objeto dibuja, con qué shader/material y por qué no se agrupó con el anterior (si el Frame Debugger lo indica).
