# Resolución — Ejercicio 2: Flash y disolución

[Ver consigna](../../../consignas/pr13/ej2.md)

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
