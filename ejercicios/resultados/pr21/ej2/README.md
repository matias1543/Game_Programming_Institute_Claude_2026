# Resolución — Ejercicio 2: Prueba técnica simulada

[Ver consigna](../../../consignas/pr21/ej2.md)

**1. Más cercano en un cono (pseudocódigo):**
```
mejor = ninguno; mejorDist2 = infinito
para cada enemigo:
    hacia = enemigo - origen
    d2 = hacia.sqrMagnitude
    si d2 > alcance²: seguir
    si dot(adelante, hacia.normalized) < cos(angulo/2): seguir
    si d2 < mejorDist2: mejor = enemigo; mejorDist2 = d2
devolver mejor
```
**2. Problemas del código de la diagnóstica:** búsqueda global cada frame, basura por el arreglo devuelto, raíz cuadrada innecesaria, `Destroy` frecuente, falta de capas.

**3. Guardado de granja:** estado mínimo (día, dinero, inventario, parcelas con cultivo y días de crecimiento, animales con estado), JSON versionado, escritura segura, guardado al dormir (diseño) para simplificar.
