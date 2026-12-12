# Resolución — Ejercicio 1: Complejidad

[Ver consigna](../../../consignas/pr03/ej1.md)

1. **O(n)** → usar `Dictionary<int, Enemigo>`: O(1)
2. **O(b·e)** (cada bala con cada enemigo) → partición espacial o el motor de física con capas
3. **O(n)** por consulta → `HashSet<(int,int)>`: O(1)
4. **O(n log n)** cada frame → ¿hace falta ordenar todo? Para el más cercano alcanza O(n); o actualizar cada N frames
5. **O(n)** (corre todos los elementos) → `Queue<T>` (O(1)) o recorrer al revés
