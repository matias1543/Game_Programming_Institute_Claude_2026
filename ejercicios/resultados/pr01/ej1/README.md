# Resolución — Ejercicio 1: Primer programa

[Ver consigna](../../../consignas/pr01/ej1.md)

**Guía:**
1. Pedir el nombre con `Console.ReadLine()`
2. Pedir la clase en un `while` hasta que sea válida (comparar en minúsculas: `.Trim().ToLower()`)
3. Con un `switch` asignar vida, ataque y defensa
4. Mostrar la ficha con interpolación de texto: `$"Vida: {vida}"`

**Errores típicos:** no contemplar mayúsculas o espacios; `ReadLine()` puede devolver `null` (usar `?? ""`).
