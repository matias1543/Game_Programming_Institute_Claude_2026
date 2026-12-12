# Resolución — Ejercicio 3: Basura cero

[Ver consigna](../../../consignas/pr15/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Fuentes típicas de basura y su corrección:**

| Fuente | Corrección |
|---|---|
| `GetComponents` / `FindObjectsByType` en `Update` | Cachear |
| `foreach` sobre colecciones no genéricas o LINQ | `for` o consultas fuera del loop |
| Concatenar `string` para la UI cada frame | Actualizar el texto solo cuando cambia el valor |
| Lambdas que capturan variables | Métodos con nombre o cachear el delegado |
| `Physics.RaycastAll` / `OverlapSphere` | Versiones `NonAlloc` con buffer |
| `new List<T>()` por frame | Reutilizar una lista y llamar a `Clear()` |

### Respuesta de referencia

**Ejemplo de documentación de 3 casos:**

| # | Dónde | Basura por frame | Corrección | Después |
|---|---|---|---|---|
| 1 | `HUD.Update`: `texto.text = "Puntaje: " + puntaje;` | 0,9 KB | Guardar el último valor y actualizar el texto solo si cambió | 0 B en la mayoría de los frames |
| 2 | `Enemigo.Update`: `GetComponents<Collider>()` | 1,1 KB | Cachear en `Awake` | 0 B |
| 3 | `Arma.Disparar`: `Physics.RaycastAll` | 0,6 KB por disparo | `Physics.RaycastNonAlloc` con un arreglo reutilizado | 0 B |

```csharp
// Caso 1 corregido
private int ultimoPuntaje = -1;
private void Update()
{
    if (puntaje == ultimoPuntaje) return;
    ultimoPuntaje = puntaje;
    texto.SetText("Puntaje: {0}", puntaje);   // TextMeshPro formatea sin crear strings
}
```

## Cómo se llega

1. Ordená por la columna *GC Alloc*
2. Abrí cada marcador hasta encontrar la línea
3. Corregí de a uno
4. Medí después de cada corrección

## Errores frecuentes

* Corregir sin medir
* Confundir asignaciones de la carga con las por frame
* Documentar sin el antes y el después

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Asignaciones encontradas con el Profiler | 3 |
| 3 casos eliminados | 4 |
| Cada caso documentado con antes y después | 3 |
