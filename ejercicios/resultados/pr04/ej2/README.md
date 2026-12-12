# Resolución — Ejercicio 2: Ramas y conflicto

[Ver consigna](../../../consignas/pr04/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Pasos para resolver un conflicto:**
1. `git merge rama` → Git marca el archivo con `<<<<<<<`, `=======`, `>>>>>>>`
2. Editar el archivo y dejar la versión correcta (a veces una combinación de las dos)
3. Compilar y probar
4. `git add archivo` y `git commit`

**Criterios del PR:** descripción clara, revisión con la plantilla, comentarios respondidos antes del merge.

### Respuesta de referencia

**Ejemplo de conflicto y resolución:**
```
<<<<<<< HEAD
int danio = Math.Max(ataque - defensa, 1);
=======
int danio = ataque - defensa / 2;
>>>>>>> rama-defensa-media
```
* **Resolución documentada:** las dos ramas cambiaron la fórmula. Se acordó combinar: la defensa cuenta a la mitad (idea de la rama 2) **y** el mínimo de 1 (idea de la rama 1):
```csharp
int danio = Math.Max(ataque - defensa / 2, 1);
```
* Después: compilar, probar los 6 casos de PR01 ej2 actualizados, `git add` y `git commit`

**Pull request de ejemplo:** título "Defensa al 50 % con daño mínimo 1"; descripción con el porqué y los casos de prueba; revisión con la plantilla; un comentario respondido ("¿por qué división entera?") antes del merge.

## Cómo se llega

1. Creá dos ramas desde el mismo commit
2. Modificá la misma línea de forma distinta en cada una
3. Hacé el merge, leé los marcadores y decidí qué queda
4. Compilá y probá antes de commitear la resolución

## Errores frecuentes

* Borrar una de las versiones sin pensar
* Dejar marcadores `<<<<<<<` en el código
* Mergear el PR sin responder los comentarios

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Conflicto provocado y resuelto | 4 |
| Resolución documentada | 3 |
| Pull request con revisión | 3 |
