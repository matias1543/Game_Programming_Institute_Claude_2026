# Resolución — Ejercicio 2: Flash y disolución

[Ver consigna](../../../consignas/pr13/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Flash (Shader Graph):** `Sample Texture 2D` → `Lerp` (A = textura, B = color de flash, T = propiedad `_Intensidad`) → *Base Color*; el alfa de la textura → *Alpha*.

**Desde C# sin duplicar materiales:**
```csharp
private static readonly int IdIntensidad = Shader.PropertyToID("_Intensidad");
private MaterialPropertyBlock bloque;

private void Awake() => bloque = new MaterialPropertyBlock();

private void SetFlash(Renderer r, float intensidad)
{
    r.GetPropertyBlock(bloque);
    bloque.SetFloat(IdIntensidad, intensidad);
    r.SetPropertyBlock(bloque);
}
```
**Disolución:** `Simple Noise` → `Step` con la propiedad `_Umbral` → *Alpha* con *Alpha Clip Threshold*; borde: un segundo `Step` con `_Umbral + ancho`, la diferencia multiplicada por un color HDR → *Emission*. Animar `_Umbral` de 0 a 1 al morir.

*Nota:* en URP, el **SRP Batcher** funciona mejor con propiedades declaradas en el material que con MaterialPropertyBlock. Con pocos objetos no importa; con muchos, medir.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using System.Collections;
using UnityEngine;

public class EfectosMaterial : MonoBehaviour
{
    private static readonly int IdIntensidad = Shader.PropertyToID("_Intensidad");
    private static readonly int IdDisolucion = Shader.PropertyToID("_Disolucion");

    [SerializeField] private Renderer render;
    [SerializeField] private float duracionFlash = 0.1f;
    [SerializeField] private float duracionDisolucion = 1f;

    private MaterialPropertyBlock bloque;

    private void Awake() => bloque = new MaterialPropertyBlock();

    public void Flash() => StartCoroutine(Animar(IdIntensidad, 1f, 0f, duracionFlash));

    public void Morir() => StartCoroutine(MorirRutina());

    private IEnumerator MorirRutina()
    {
        yield return Animar(IdDisolucion, 0f, 1f, duracionDisolucion);
        Destroy(gameObject);
    }

    private IEnumerator Animar(int id, float desde, float hasta, float duracion)
    {
        for (float t = 0f; t < duracion; t += Time.deltaTime)
        {
            Aplicar(id, Mathf.Lerp(desde, hasta, t / duracion));
            yield return null;
        }
        Aplicar(id, hasta);
    }

    private void Aplicar(int id, float valor)
    {
        render.GetPropertyBlock(bloque);      // conservar las otras propiedades del bloque
        bloque.SetFloat(id, valor);
        render.SetPropertyBlock(bloque);
    }
}
```

</details>

**Disolución (Shader Graph):**
1. `Simple Noise` (escala ≈ 30) → valor de ruido por píxel
2. `Step` (Edge = `_Disolucion`, In = ruido) → 0 o 1 → *Alpha*; *Alpha Clip Threshold* = 0,5 (activar *Alpha Clipping*)
3. Borde: `Step` (Edge = `_Disolucion` + `_AnchoBorde`, In = ruido) − el `Step` anterior = una franja fina → multiplicar por un color HDR → *Emission*
4. Con `_Disolucion` = 0 se ve entero; con 1, desaparece

## Cómo se llega

1. Hacé el flash en Shader Graph y probalo cambiando el valor en el material
2. Controlalo desde C# con un `MaterialPropertyBlock`
3. Hacé la disolución con ruido y `Step`
4. Agregá el borde y la animación al morir

## Errores frecuentes

* Usar `renderer.material` (crea una copia por objeto)
* Olvidar activar *Alpha Clipping*
* No destruir el objeto al terminar la disolución

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Flash con intensidad desde C# | 3 |
| MaterialPropertyBlock sin duplicar materiales | 2 |
| Disolución con ruido y borde | 3 |
| Animado al morir | 2 |
