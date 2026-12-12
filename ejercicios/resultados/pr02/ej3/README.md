# Resolución — Ejercicio 3: Valor y referencia

[Ver consigna](../../../consignas/pr02/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Demostración mínima:**
```csharp
struct PuntoS { public int X; }
class  PuntoC { public int X; }

var s1 = new PuntoS { X = 1 }; var s2 = s1; s2.X = 99;   // s1.X sigue en 1 (copia)
var c1 = new PuntoC { X = 1 }; var c2 = c1; c2.X = 99;   // c1.X pasa a 99 (misma referencia)
```
**Unity:** `transform.position` devuelve una **copia** del `struct Vector3`. Modificar `.x` de esa copia no tendría efecto, así que el compilador lo prohíbe. Se copia, se modifica y se asigna de vuelta.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
var s1 = new PuntoS { X = 1 };
var s2 = s1;          // copia
s2.X = 99;
Console.WriteLine($"struct: s1.X = {s1.X}, s2.X = {s2.X}");   // 1, 99

var c1 = new PuntoC { X = 1 };
var c2 = c1;          // misma referencia
c2.X = 99;
Console.WriteLine($"class:  c1.X = {c1.X}, c2.X = {c2.X}");   // 99, 99

CambiarS(s1); CambiarC(c1);
Console.WriteLine($"Después de las funciones: s1.X = {s1.X}, c1.X = {c1.X}"); // 1, -5

static void CambiarS(PuntoS p) => p.X = -5;   // modifica una copia
static void CambiarC(PuntoC p) => p.X = -5;   // modifica el objeto original

struct PuntoS { public int X; }
class PuntoC { public int X; }
```

</details>

**En Unity:**
```csharp
// transform.position.x = 5;           // no compila: position devuelve una copia
Vector3 p = transform.position;        // 1. copiar
p.x = 5f;                              // 2. modificar la copia
transform.position = p;                // 3. asignar de vuelta
```

## Cómo se llega

1. Escribí el mismo experimento con un `struct` y con una `class`
2. Mostrá el valor del original después de modificar la copia
3. Repetí pasando cada uno a una función
4. Relacioná con `Vector3` (struct) y `transform.position` (propiedad que devuelve una copia)

## Errores frecuentes

* Decir que el struct "no se puede modificar" (sí se puede, pero la copia)
* No mostrar el caso de la función
* Explicar Unity sin la palabra copia

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Demostración de asignación | 3 |
| Demostración de paso a funciones | 3 |
| Explicación de Unity correcta | 3 |
| Claridad | 1 |
