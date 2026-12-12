# Resolución — Ejercicio 1: Complejidad

[Ver consigna](../../../consignas/pr03/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

1. **O(n)** → usar `Dictionary<int, Enemigo>`: O(1)
2. **O(b·e)** (cada bala con cada enemigo) → partición espacial o el motor de física con capas
3. **O(n)** por consulta → `HashSet<(int,int)>`: O(1)
4. **O(n log n)** cada frame → ¿hace falta ordenar todo? Para el más cercano alcanza O(n); o actualizar cada N frames
5. **O(n)** (corre todos los elementos) → `Queue<T>` (O(1)) o recorrer al revés

### Respuesta de referencia

**Tabla completa:**

| Operación | Complejidad | Mejor opción | Nueva complejidad |
|---|---|---|---|
| Buscar enemigo por ID en `List` | O(n) | `Dictionary<int, Enemigo>` | O(1) |
| Cada bala con cada enemigo | O(b·e) | Grilla espacial o física con capas | ≈ O(b + e) |
| Celda visitada con `List<(int,int)>` | O(n) por consulta | `HashSet<(int,int)>` | O(1) |
| Ordenar 1.000 enemigos por distancia cada frame | O(n log n) | Si solo hace falta el más cercano, un recorrido | O(n) |
| Sacar el primero de una `List` de 10.000 | O(n) | `Queue<T>` | O(1) |

**Cuenta de ejemplo:** 200 balas contra 300 enemigos = 60.000 comparaciones por frame; con una grilla donde cada bala revisa solo su celda y las vecinas (≈ 5 enemigos), son ≈ 1.000.

## Cómo se llega

1. Para cada operación, contá cuántos elementos se recorren en el peor caso
2. Identificá qué operación se repite mucho (por frame, por consulta)
3. Buscá la estructura que hace esa operación en O(1) u O(log n)
4. Preguntate si hace falta hacerla toda (ordenar todo vs. buscar el mínimo)

## Errores frecuentes

* Dar O(n²) a la búsqueda simple
* Proponer una estructura sin decir qué operación mejora
* Olvidar que sacar el primero de una `List` corre todos los elementos

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| 5 complejidades correctas | 5 |
| Alternativas adecuadas | 3 |
| Justificación | 2 |
