# Resolución — Ejercicio 1: Evaluación diagnóstica completa

[Ver consigna](../../../consignas/diagnostico/ej1.md)

## Parte B — Respuestas de referencia
1. Un **game loop** es un ciclo que se repite muchas veces por segundo (leer input → actualizar → dibujar), haga algo el jugador o no. Una aplicación tradicional **espera eventos** y responde; el juego **simula continuamente**.
2. Depende del framerate: a 30 fps se mueve 150 u/s y a 144 fps, 720 u/s. Se corrige multiplicando por `Time.deltaTime` (velocidad en unidades por **segundo**).
3. Una magnitud con dirección. Normalizarlo deja solo la **dirección** (magnitud 1): sirve para moverse a una velocidad fija en cualquier dirección.
4. Un **diccionario** (`Dictionary<int, Enemigo>`): búsqueda por clave en O(1). Una lista requeriría recorrerla (O(n)).
5. La herencia profunda se rompe cuando aparecen combinaciones no previstas; la **composición** arma el comportamiento con piezas. Unity se basa en composición (componentes).
6. Cada creación y destrucción asigna y libera memoria; el **garbage collector** tiene que limpiar y puede pausar el juego (tirones). Solución: object pooling.
7. Porque el cliente está en la computadora del jugador: puede ser modificado para mentir (posición, daño, recursos). El servidor tiene que **validar**.

## Parte D
* Busca **todos** los objetos con la etiqueta en **cada frame** (lento y genera basura) y destruye a los que estén a menos de 5 unidades
* Problemas: búsqueda global en `Update`; `Distance` usa raíz cuadrada (alcanza con `sqrMagnitude` para comparar); `Destroy` en lugar de un pool si pasa seguido; mejor usar un trigger o `OverlapSphere` con capas

## Parte C — Criterios de suficiencia
* Inventario: apila, rechaza por peso, maneja cantidades inválidas
* BFS: correcto y con el caso "sin camino"
* Juego: loop claro, validación de entrada
* Git: commits chicos con mensajes claros
