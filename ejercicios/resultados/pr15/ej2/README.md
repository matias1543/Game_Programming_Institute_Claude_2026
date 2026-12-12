# Resolución — Ejercicio 2: Escena de estrés

[Ver consigna](../../../consignas/pr15/ej2.md)

**Diagnóstico esperado:** buscar al más cercano entre 2.000 objetos, cada uno, cada frame = 2.000 × 2.000 = **4.000.000** de comparaciones por frame (O(n²)).

**Partición espacial (pseudocódigo):**
```
cada frame:
    vaciar celdas
    para cada objeto: celda = (floor(x / tam), floor(y / tam)); agregarlo a esa celda
    para cada objeto:
        buscar solo en su celda y las 8 vecinas (ampliar el radio si no encuentra)
```
Con objetos repartidos de forma pareja, cada búsqueda revisa unos pocos objetos → cerca de O(n). **Medir antes y después** y reportar el tiempo de frame de ambos.
