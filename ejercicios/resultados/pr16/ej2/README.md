# Resolución — Ejercicio 2: Tests del inventario

[Ver consigna](../../../consignas/pr16/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Casos mínimos:**
1. Agregar a un inventario vacío
2. Apilar hasta el máximo
3. Desbordar una pila (el resto va a otro espacio)
4. Inventario lleno devuelve sobrante
5. Quitar cantidad exacta
6. Quitar más de lo que hay no quita nada y devuelve falso
7. Objeto no apilable ocupa un espacio por unidad
8. El evento `OnCambio` se dispara al agregar y al quitar (y no al fallar)

**Clave:** la clase `Inventario` no hereda de `MonoBehaviour`; el componente de Unity solo la contiene y conecta la UI.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using NUnit.Framework;
using UnityEngine;

public class InventarioTests
{
    private DefinicionObjeto pocion, espada;
    private Inventario inv;

    [SetUp]
    public void Preparar()
    {
        pocion = ScriptableObject.CreateInstance<DefinicionObjeto>();
        pocion.maxPila = 10;
        espada = ScriptableObject.CreateInstance<DefinicionObjeto>();
        espada.maxPila = 1;
        inv = new Inventario(3);
    }

    [Test] public void AgregarAVacio() { Assert.AreEqual(0, inv.Agregar(pocion, 5)); Assert.AreEqual(5, inv.Espacios[0].Cantidad); }

    [Test] public void ApilaHastaElMaximo() { inv.Agregar(pocion, 4); inv.Agregar(pocion, 6); Assert.AreEqual(10, inv.Espacios[0].Cantidad); Assert.IsTrue(inv.Espacios[1].Vacio); }

    [Test] public void DesbordeVaAOtroEspacio() { inv.Agregar(pocion, 13); Assert.AreEqual(10, inv.Espacios[0].Cantidad); Assert.AreEqual(3, inv.Espacios[1].Cantidad); }

    [Test] public void LlenoDevuelveSobrante() { Assert.AreEqual(2, inv.Agregar(espada, 5)); }

    [Test] public void QuitarExacto() { inv.Agregar(pocion, 5); Assert.IsTrue(inv.Quitar(pocion, 5)); Assert.IsTrue(inv.Espacios[0].Vacio); }

    [Test] public void QuitarDeMasNoCambiaNada() { inv.Agregar(pocion, 5); Assert.IsFalse(inv.Quitar(pocion, 6)); Assert.AreEqual(5, inv.Espacios[0].Cantidad); }

    [Test] public void QuitarDeVariasPilas() { inv.Agregar(pocion, 15); Assert.IsTrue(inv.Quitar(pocion, 12)); Assert.AreEqual(3, inv.Espacios[0].Cantidad + inv.Espacios[1].Cantidad); }

    [Test] public void NoApilablesOcupanUnEspacioCadaUno() { inv.Agregar(espada, 2); Assert.AreEqual(1, inv.Espacios[0].Cantidad); Assert.AreEqual(1, inv.Espacios[1].Cantidad); }

    [TearDown]
    public void Limpiar()
    {
        Object.DestroyImmediate(pocion);
        Object.DestroyImmediate(espada);
    }
}
```

</details>

(Los tests usan el `Inventario` de PR10 ej3. Van en una carpeta con un *Assembly Definition* de tests de Edit Mode que referencia al ensamblado del juego.)

## Cómo se llega

1. Asegurate de que el inventario no dependa de `MonoBehaviour`
2. Creá el ensamblado de tests
3. Escribí un test por caso límite
4. Correlos y corregí lo que falle

## Errores frecuentes

* Tests que dependen de una escena
* Un test que verifica muchas cosas
* Solo casos felices

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Lógica separada sin MonoBehaviour | 2 |
| 8 tests | 3 |
| Casos límite cubiertos | 3 |
| Tests que pasan y nombres claros | 2 |
