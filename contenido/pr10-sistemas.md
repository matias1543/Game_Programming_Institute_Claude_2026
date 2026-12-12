# PR10 — Sistemas de gameplay

> **Departamento:** Programación y Tecnología · **Profesor responsable:** Profesor de Programación de Videojuegos · **Clases:** 4 · **Correlativas:** PR08, PR09
>
> **Objetivos de aprendizaje**
> * Implementar los sistemas que aparecen en casi todos los juegos: interacción, vida y daño, combate, inventario y UI
> * Diseñar los sistemas para que diseño pueda ajustarlos sin tocar código
> * Conectar sistemas sin acoplarlos
>
> **Conocimientos previos:** PR08, PR09. Se recomienda haber cursado Game Design GD09–GD12

## Clase 1 — Interacción y vida

### Interacción
* Problema: el jugador puede interactuar con puertas, palancas, cofres y NPCs
* Diseño:
  * Una interfaz `IInteractuable` con `Interactuar(jugador)` y un texto de ayuda
  * El jugador detecta el interactuable más cercano (trigger o `OverlapSphere`) y muestra el aviso
  * Cada objeto implementa su comportamiento

```
cada frame:
    candidatos = interactuables dentro del radio
    objetivo = el más cercano (o el que está delante)
    mostrar aviso del objetivo
    si se presionó Interactuar: objetivo.Interactuar(jugador)
```

### Vida y daño
* Componente `Vida` reutilizable (jugador, enemigos, barriles) con eventos `OnDanio` y `OnMuerte`
* **Datos del daño** como estructura (cantidad, tipo, origen, punto de impacto), no solo un `int`: permite resistencias, knockback y efectos
* **Invulnerabilidad temporal** (*i-frames*) después de recibir daño

## Clase 2 — Combate

* **Hitboxes y hurtboxes**: la zona que golpea (activa solo durante los frames activos del ataque) y la zona que recibe
* **Ataques por datos**: cada ataque es un asset con daño, alcance, tiempos (startup, activo, recovery), knockback y efectos
* **Animation Events** o tiempos por código para activar la hitbox en el frame exacto
* **Evitar golpes múltiples**: un ataque golpea a cada objetivo una sola vez (registro de objetivos ya golpeados)
* **Proyectiles**: con pool (PR09); raycast para disparos instantáneos
* **Feedback**: hit stop, flash, sonido, partículas, mediante eventos (PR08)

## Clase 3 — Inventario

* Decisiones de diseño que cambian la implementación: ¿por espacios o por peso? ¿se apilan los objetos? ¿grilla tipo *Resident Evil*?
* Modelo de datos:
  * **Definición del objeto** (ScriptableObject): nombre, ícono, apilable, máximo por pila, tipo
  * **Instancia en el inventario**: referencia a la definición + cantidad (+ durabilidad u otros estados)
  * **Inventario**: lista de espacios, con operaciones `Agregar`, `Quitar`, `Tiene`, `Mover`, y un evento `OnCambio`
* **Separar el modelo de la vista**: el inventario no sabe nada de la UI; la UI escucha `OnCambio` y se redibuja
* Casos límite: inventario lleno, agregar más de lo que entra en una pila, objetos no apilables

## Clase 4 — UI desde el código

* **uGUI** (Canvas): el sistema clásico, muy difundido
* **UI Toolkit**: sistema moderno basado en documentos (UXML) y estilos (USS), recomendado por Unity para UI nueva, en particular en herramientas y menús
* Patrón práctico: **la UI observa el estado y lo muestra**; no guarda estado propio del juego (una barra de vida lee la vida, no la calcula)
* Pantallas: menú principal, pausa (con `Time.timeScale`), opciones (con guardado, PR12), HUD
* Navegación con teclado y joystick, no solo mouse (accesibilidad)

## Ejemplos resueltos

### Ejemplo resuelto: datos de un golpe
```csharp
public readonly struct DatosDanio
{
    public readonly int Cantidad;
    public readonly Vector3 Punto;        // para las partículas
    public readonly Vector3 Empuje;       // dirección y fuerza del knockback
    public readonly GameObject Atacante;  // para no dañarse a sí mismo y para estadísticas
    public readonly TipoDanio Tipo;       // fuego, hielo...: resistencias

    public DatosDanio(int cantidad, Vector3 punto, Vector3 empuje, GameObject atacante = null, TipoDanio tipo = TipoDanio.Fisico)
    { Cantidad = cantidad; Punto = punto; Empuje = empuje; Atacante = atacante; Tipo = tipo; }
}
```
Un solo método `RecibirDanio(DatosDanio)` sirve para espadas, trampas, caídas y explosiones.

### Ejemplo en un juego
* En los juegos de acción, el sistema de interacción suele ser uno solo: puertas, palancas, personajes y cofres comparten el mismo botón y el mismo aviso

### Contraejemplo
* Un inventario donde la UI guarda qué objeto hay en cada casillero: al cerrar la ventana o cambiar de escena, se pierde

## Errores frecuentes
* La UI que modifica directamente el estado del juego
* Hitboxes activas durante toda la animación
* Inventario mezclado con la UI (imposible de testear)
* Daño representado solo con un `int` cuando el diseño pide tipos y resistencias
* Interacción que depende del orden de los triggers

## Actividades prácticas
* [Ejercicios de PR10](../ejercicios/consignas/pr10/README.md) · [Resoluciones](../ejercicios/resultados/pr10/README.md)

## Criterios de evaluación
* Sistemas reutilizables, configurables por datos y desacoplados de la UI
* Casos límite contemplados
* Conexión entre sistemas por eventos o interfaces bien elegidas

## Bibliografía y material complementario
* [Unity Manual — UI Toolkit](https://docs.unity3d.com/Manual/UIElements.html)
* [Unity Manual — Animation Events](https://docs.unity3d.com/Manual/script-AnimationWindowEvent.html)
* Nystrom, R. — *Game Programming Patterns* (Observer, Component, Type Object)

## Autoevaluación
1. ¿Por qué conviene una interfaz `IInteractuable`?
2. ¿Qué datos agregarías a un "golpe" además de la cantidad de daño?
3. ¿Qué diferencia hay entre la definición de un objeto y su instancia en el inventario?
4. ¿Cómo evitás que un ataque golpee varias veces al mismo enemigo?
5. ¿Por qué la UI no debería guardar estado del juego?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Para que el jugador interactúe con cualquier objeto sin conocer su tipo: se agregan objetos nuevos sin tocar el código del jugador.
2. El punto de impacto, la dirección y fuerza del empuje, quién atacó, el tipo de daño (fuego, físico) y si es crítico.
3. La **definición** (un ScriptableObject) tiene los datos fijos y compartidos: nombre, ícono, pila máxima. La **instancia** en el inventario tiene el estado propio: cantidad, durabilidad.
4. Guardando en un conjunto (`HashSet`) a quién ya se golpeó durante ese ataque y vaciándolo al empezar el siguiente.
5. Porque la UI se destruye, se recrea y depende de la pantalla; el estado tiene que vivir en el modelo, para guardarlo, testearlo y mostrarlo en cualquier vista.

</details>
