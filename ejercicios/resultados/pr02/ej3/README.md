# Resolución — Ejercicio 3: Valor y referencia

[Ver consigna](../../../consignas/pr02/ej3.md)

**Demostración mínima:**
```csharp
struct PuntoS { public int X; }
class  PuntoC { public int X; }

var s1 = new PuntoS { X = 1 }; var s2 = s1; s2.X = 99;   // s1.X sigue en 1 (copia)
var c1 = new PuntoC { X = 1 }; var c2 = c1; c2.X = 99;   // c1.X pasa a 99 (misma referencia)
```
**Unity:** `transform.position` devuelve una **copia** del `struct Vector3`. Modificar `.x` de esa copia no tendría efecto, así que el compilador lo prohíbe. Se copia, se modifica y se asigna de vuelta.
