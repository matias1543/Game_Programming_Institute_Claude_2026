# Resolución — Ejercicio 1: Pipeline

[Ver consigna](../../../consignas/pr13/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Diagrama esperado:** vértices del modelo (espacio de objeto) → matriz de modelo (mundo) → matriz de vista (cámara) → matriz de proyección (recorte) → rasterización → fragment shader → profundidad y mezcla → imagen.

**Frame Debugger:** para cada draw call, anotar qué objeto dibuja, con qué shader/material y por qué no se agrupó con el anterior (si el Frame Debugger lo indica).

### Respuesta de referencia

**Diagrama de referencia:**
```mermaid
flowchart LR
    A[Vértices del modelo<br/>espacio de objeto] -->|matriz de modelo| B[Espacio de mundo]
    B -->|matriz de vista| C[Espacio de cámara]
    C -->|matriz de proyección| D[Espacio de recorte]
    D -->|división por w y viewport| E[Coordenadas de pantalla]
    E --> F[Rasterización<br/>el triángulo se vuelve fragmentos]
    F --> G[Fragment shader<br/>color de cada fragmento]
    G --> H[Prueba de profundidad y mezcla]
    H --> I[Imagen final]
```

**3 draw calls descritas (ejemplo de una escena con un personaje, un piso y monedas):**

| # | Qué dibuja | Shader / material | Observación |
|---|---|---|---|
| 1 | El piso | URP/Lit, material `Piso` | Opaco: se dibuja antes que lo transparente |
| 2 | 10 monedas | URP/Lit, material `Moneda` | Agrupadas por el SRP Batcher (mismo shader) |
| 3 | El cristal de una ventana | URP/Lit transparente | Se dibuja al final, de atrás hacia adelante, porque mezcla con lo que hay detrás |

## Cómo se llega

1. Seguí un vértice por cada espacio
2. Dibujá el diagrama
3. Abrí el Frame Debugger y avanzá draw call por draw call
4. Anotá qué dibuja cada una

## Errores frecuentes

* Saltar la rasterización
* Confundir el orden de las matrices
* Describir draw calls sin abrir el Frame Debugger

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Diagrama con las etapas en orden | 4 |
| Cada transformación nombrada | 2 |
| 3 draw calls descritas con el Frame Debugger | 3 |
| Por qué se agrupan o no | 1 |
