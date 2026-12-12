# Resolución — Ejercicio 2: Calculadora de daño

[Ver consigna](../../../consignas/pr01/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Pseudocódigo:**
```
función CalcularDanio(ataque, defensa, esCritico):
    danio = max(ataque - defensa, 1)
    si esCritico: danio = danio * 2
    devolver danio
```
**Casos de prueba sugeridos:** (10, 3, no) → 7 · (10, 3, sí) → 14 · (3, 10, no) → 1 · (3, 10, sí) → 2 · (0, 0, no) → 1 · (10, 10, no) → 1

**Decisión a justificar:** ¿el crítico se aplica antes o después del mínimo? (cambia el resultado cuando la defensa es mayor que el ataque).

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
int CalcularDanio(int ataque, int defensa, bool esCritico)
{
    int danio = Math.Max(ataque - defensa, 1);
    if (esCritico) danio *= 2;
    return danio;
}

var casos = new (int ataque, int defensa, bool critico, int esperado)[]
{
    (10, 3, false, 7),
    (10, 3, true, 14),
    (3, 10, false, 1),
    (3, 10, true, 2),
    (0, 0, false, 1),
    (10, 10, false, 1),
};

foreach (var c in casos)
{
    int obtenido = CalcularDanio(c.ataque, c.defensa, c.critico);
    string estado = obtenido == c.esperado ? "OK" : "ERROR";
    Console.WriteLine($"{estado}: ({c.ataque}, {c.defensa}, {c.critico}) -> {obtenido} (esperado {c.esperado})");
}
```

</details>

**Decisión documentada:** el crítico se aplica **después** del mínimo. Así, aunque la defensa sea mayor que el ataque, un crítico hace 2 y no 1: el jugador siente que el crítico siempre cuenta.

## Cómo se llega

1. Escribí la fórmula en papel con 2 ejemplos
2. Decidí el orden: primero el mínimo, después el crítico (o al revés) y anotalo
3. Armá la tabla de casos con el resultado esperado **antes** de correr el programa
4. Compará automáticamente obtenido contra esperado

## Errores frecuentes

* Calcular el resultado esperado mirando lo que da el programa
* Olvidar el mínimo de 1
* No probar defensa mayor que ataque

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Función correcta | 4 |
| 6 casos con resultados esperados | 3 |
| Casos límite incluidos | 2 |
| Decisión del crítico justificada | 1 |
