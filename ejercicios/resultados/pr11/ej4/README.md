# Resolución — Ejercicio 4: Behaviour tree o utility

[Ver consigna](../../../consignas/pr11/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Criterios:**
* **Behaviour tree**: selector en la raíz (¿muriendo? → retirarse · ¿recibió daño hace poco? → cubrirse · ¿ve al jugador? → secuencia: llamar refuerzos si no lo hizo → atacar · si no → patrullar)
* **Utility**: puntaje de cada acción con curvas (hambre alta → comer muy valioso); elegir la de mayor puntaje con algo de inercia para que no cambie de acción cada frame
* **Justificación**: por qué no alcanza (o sí alcanzaría) una máquina de estados

### Respuesta de referencia

**Ejemplo de respuesta (utility AI para el aldeano):**

| Acción | Puntaje | Curva |
|---|---|---|
| Comer | hambre² | Cuadrática: poco urgente al principio, muy urgente al final |
| Dormir | cansancio, × 1,5 de noche | Lineal con bonus por hora |
| Trabajar | 0,6 × (1 − hambre) × (1 − cansancio) | Valor base que baja si hay necesidades |

```
cada 0,5 s:
    para cada acción: puntaje = curva(necesidades)
    si la acción actual sigue a menos de 0,1 del mejor puntaje: seguir (inercia)
    si no: cambiar a la de mayor puntaje
```

**Ejemplo:** hambre 0,7 y cansancio 0,3 a la tarde → comer 0,49 · dormir 0,30 · trabajar 0,6 × 0,3 × 0,7 = 0,13 → **come**.

**Por qué no una máquina de estados:** con 3 necesidades que cambian de forma continua, las transiciones serían "si hambre > X y cansancio < Y y no es de noche...": crecen con cada acción nueva. En utility, agregar una acción es agregar una curva.

## Cómo se llega

1. Elegí la opción que más te sirva para tu proyecto
2. Diseñá en papel el árbol o las curvas
3. Implementá y mostrá el comportamiento con un registro o Gizmos
4. Compará con cómo sería con estados

## Errores frecuentes

* Utility que cambia de acción cada frame
* Árbol sin prioridades claras
* No justificar frente a una máquina de estados

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Opción implementada y funcionando | 4 |
| Estructura correcta (selector o curvas) | 2 |
| Comportamiento estable (sin cambios cada frame) | 2 |
| Comparación con máquina de estados | 2 |
