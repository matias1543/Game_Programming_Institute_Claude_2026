# Resolución — Ejercicio 2: Unreal

[Ver consigna](../../../consignas/pr18/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Guía:** Blueprint de personaje basado en `Character`; actor `Recolectable` con colisión que suma al contador del personaje (o del `GameState`); la puerta escucha un *Event Dispatcher* (el equivalente a un evento) cuando el contador llega a 3 y se abre con una *Timeline*.

### Respuesta de referencia

**Pasos de referencia (Blueprints):**
1. **BP_Recolectable** (Actor): `Static Mesh` + `Sphere Collision`. Evento `OnComponentBeginOverlap` → *Cast To* BP_Personaje → si funciona, llamar a `SumarObjeto` en el personaje → `DestroyActor`
2. **BP_Personaje** (basado en `Character`): variable `Recogidos` (Integer). Función `SumarObjeto`: `Recogidos + 1` → si `Recogidos >= 3`, llamar al *Event Dispatcher* `OnTresObjetos`
3. **BP_Puerta** (Actor): en `BeginPlay`, `Get Player Character` → *Cast To* BP_Personaje → `Bind Event to OnTresObjetos` → evento `Abrir`
4. `Abrir` → *Timeline* de 1 s con una curva de 0 a 1 → `Lerp (Rotator)` entre 0° y 90° → `Set Relative Rotation` de la hoja de la puerta

**Equivalencias:** el *Event Dispatcher* es el evento de C#; `Bind Event` es el `+=`; la *Timeline* reemplaza a una corrutina que interpola.

## Cómo se llega

1. Creá un proyecto en blanco de tercera persona
2. Hacé el recolectable
3. Hacé el contador en el personaje
4. Conectá la puerta con un *Event Dispatcher*

## Errores frecuentes

* La puerta pregunta el contador cada frame (*Tick*)
* Recolectables que suman dos veces
* No animar la puerta

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Recolectables funcionando | 3 |
| Contador en el personaje o en el GameState | 2 |
| Puerta que escucha un Event Dispatcher | 3 |
| Apertura animada | 2 |
