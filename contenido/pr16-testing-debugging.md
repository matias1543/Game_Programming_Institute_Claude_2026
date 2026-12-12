# PR16 — Testing y debugging

> **Departamento:** Programación y Tecnología · **Profesor responsable:** Profesor de Programación de Videojuegos (con el Profesor de Quality Assurance) · **Clases:** 2 · **Correlativas:** PR09
>
> **Objetivos de aprendizaje**
> * Depurar de forma sistemática (reproducir, aislar, corregir, verificar)
> * Escribir tests automáticos donde aportan valor
> * Diseñar código fácil de probar
> * Reportar y priorizar bugs
>
> **Conocimientos previos:** PR09

## Clase 1 — Debugging sistemático

### Proceso
1. **Reproducir**: pasos exactos para que el bug aparezca siempre (si no se reproduce, no se puede verificar la corrección)
2. **Aislar**: reducir el caso al mínimo (¿pasa en una escena vacía? ¿con un solo enemigo?)
3. **Formular una hipótesis** y comprobarla (no cambiar cosas al azar)
4. **Corregir** la causa, no el síntoma
5. **Verificar** y, si se puede, agregar un test que lo detecte si vuelve

### Herramientas
* **Depurador** conectado a Unity (Visual Studio, Rider, VS Code): breakpoints, breakpoints condicionales, inspeccionar variables en Play Mode
* **Logs** con contexto: `Debug.Log($"Daño {danio} a {name}", this)` (el segundo parámetro resalta el objeto al hacer clic)
* **Visualización**: Gizmos, `Debug.DrawRay`, texto en pantalla con el estado
* **Consola de desarrollo** dentro del juego (comandos para teletransportarse, invencibilidad, generar enemigos)
* **Modo lento y paso a paso**: `Time.timeScale` bajo, botón de pausa del editor, avanzar frame a frame

### Bugs típicos de juegos
* Dependen del **orden** de ejecución entre scripts
* Dependen del **framerate** (falta de `deltaTime`)
* **Condiciones de carrera** con corrutinas y async
* Referencias a objetos destruidos
* Errores de punto flotante (comparar `float` con `==`)

## Clase 2 — Tests automáticos

* **Unity Test Framework** (basado en NUnit):
  * **Edit Mode tests**: lógica pura, muy rápidos
  * **Play Mode tests**: requieren el loop del motor (física, escenas)
```csharp
using NUnit.Framework;

public class InventarioTests
{
    [Test]
    public void Agregar_ObjetoApilable_SumaEnLaMismaPila()
    {
        var inventario = new Inventario(capacidad: 10);
        inventario.Agregar("pocion", 3);
        inventario.Agregar("pocion", 2);
        Assert.AreEqual(5, inventario.Cantidad("pocion"));
    }
}
```
* **Qué testear**: lógica con reglas claras y casos límite (inventario, economía, daño, guardado, pathfinding)
* **Qué no conviene testear automáticamente**: el "feel", lo visual, lo que cambia todos los días en un prototipo
* **Diseñar para testear**: separar la lógica en clases de C# comunes (sin `MonoBehaviour`) que el componente usa. Así la lógica se prueba sin escenas
* **Tests de humo**: abrir cada escena y verificar que no haya errores
* **QA manual** y **playtesting** siguen siendo imprescindibles (ver Game Design GD16)

### Reporte de bugs
* Plantilla: [reporte de bug](../plantillas/reporte-bug.md)
* Severidad (bloqueante, alta, media, baja) y prioridad (cuándo se arregla) no son lo mismo

## Ejemplos resueltos

### Ejemplo resuelto: test de un caso límite
```csharp
[Test]
public void DanioNoBajaDeCero()
{
    var vida = new ModeloVida(10);
    vida.RecibirDanio(25);
    Assert.AreEqual(0, vida.Actual);
}
```
El test documenta la regla y la protege: si mañana alguien cambia la fórmula, el test avisa.

### Ejemplo en un equipo
* Un bug clasificado como **severidad alta** (el juego se cierra) pero **prioridad baja** (solo pasa en un idioma que todavía no se publica) se agenda para después; uno de severidad baja en la primera pantalla del juego puede ser prioridad alta

### Contraejemplo
* Un test que verifica que el salto "se siente bien": la sensación se evalúa con personas, no con asserts

## Errores frecuentes
* "Arreglar" sin poder reproducir el bug
* Cambiar varias cosas a la vez y no saber cuál lo corrigió
* Dejar `Debug.Log` por todos lados en el build final (tienen costo)
* Querer testear todo o no testear nada

## Actividades prácticas
* [Ejercicios de PR16](../ejercicios/consignas/pr16/README.md) · [Resoluciones](../ejercicios/resultados/pr16/README.md)

## Criterios de evaluación
* Proceso de depuración documentado y sistemático
* Tests útiles sobre la lógica con casos límite
* Código separado para poder testearlo

## Bibliografía y material complementario
* [Unity Test Framework](https://docs.unity3d.com/Packages/com.unity.test-framework@latest)
* [Microsoft Learn — Depuración en Visual Studio](https://learn.microsoft.com/es-es/visualstudio/debugger/)
* Libro: *The Pragmatic Programmer* — David Thomas y Andrew Hunt (capítulos de depuración y testing)

## Autoevaluación
1. ¿Por qué el primer paso es reproducir el bug?
2. ¿Qué diferencia hay entre los tests de Edit Mode y Play Mode?
3. ¿Cómo separás la lógica para poder testearla sin escenas?
4. ¿Qué no conviene testear automáticamente en un juego?
5. ¿Qué diferencia hay entre severidad y prioridad?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Porque sin reproducirlo no se puede saber qué lo causa ni comprobar si la corrección funcionó.
2. **Edit Mode**: corren sin entrar en Play Mode, rápidos, para lógica pura. **Play Mode**: corren el juego (frames, física, escenas), más lentos, para comportamiento integrado.
3. Poniendo la lógica en clases de C# que no heredan de `MonoBehaviour` (por ejemplo, el inventario o el cálculo de daño) y dejando a los componentes solo como conexión con Unity.
4. Lo que se evalúa con personas: la sensación del control, si es divertido, si el arte se lee bien; y lo que cambia todo el tiempo en el prototipo.
5. **Severidad**: cuánto daño causa el bug (se cierra el juego, se pierde la partida). **Prioridad**: cuándo conviene arreglarlo según el impacto en el proyecto y los jugadores.

</details>
