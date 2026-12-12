# Resolución — Ejercicio 3: Basura cero

[Ver consigna](../../../consignas/pr15/ej3.md)

**Fuentes típicas de basura y su corrección:**

| Fuente | Corrección |
|---|---|
| `GetComponents` / `FindObjectsByType` en `Update` | Cachear |
| `foreach` sobre colecciones no genéricas o LINQ | `for` o consultas fuera del loop |
| Concatenar `string` para la UI cada frame | Actualizar el texto solo cuando cambia el valor |
| Lambdas que capturan variables | Métodos con nombre o cachear el delegado |
| `Physics.RaycastAll` / `OverlapSphere` | Versiones `NonAlloc` con buffer |
| `new List<T>()` por frame | Reutilizar una lista y llamar a `Clear()` |
