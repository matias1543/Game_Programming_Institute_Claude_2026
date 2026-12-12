# Resolución — Ejercicio 3: Validador

[Ver consigna](../../../consignas/pr14/ej3.md)

**Pseudocódigo:**
```
[MenuItem("Herramientas/Validar escena")]
errores = []
para cada Enemigo en la escena:
    si datos == null: errores.Add($"{nombre}: sin datos")
    si puntosPatrulla vacío: errores.Add(...)
para cada componente que implementa IInteractuable:
    si no tiene Collider: errores.Add(...)
mostrar errores en la consola con el objeto como contexto (clic para seleccionarlo)
```
**Justificación:** estos errores se descubren tarde (en un playtest o en el build) y cuestan más que la herramienta.
