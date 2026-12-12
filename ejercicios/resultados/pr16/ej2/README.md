# Resolución — Ejercicio 2: Tests del inventario

[Ver consigna](../../../consignas/pr16/ej2.md)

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
