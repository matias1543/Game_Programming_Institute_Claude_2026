# PR14 — Herramientas y extensión del editor

> **Departamento:** Programación y Tecnología · **Profesor responsable:** Profesor de Arquitectura de Software (área de desarrollo de herramientas) · **Clases:** 2 · **Correlativas:** PR09
>
> **Objetivos de aprendizaje**
> * Detectar tareas del equipo que conviene automatizar
> * Extender el editor de Unity: atributos, inspectores, ventanas, gizmos y menús
> * Diseñar herramientas pensando en quien las usa (diseñadores, artistas)
>
> **Conocimientos previos:** PR09

## Clase 1 — Por qué y cuándo hacer herramientas

* Una buena herramienta multiplica la productividad de **todo el equipo**: un diseñador que ajusta enemigos en una ventana en lugar de pedirle cambios a un programador
* **Cuándo vale la pena**: la tarea se repite muchas veces, es propensa a errores o bloquea a otras personas
* **Cuándo no**: se hace una vez, o la herramienta tarda más que hacer la tarea a mano durante todo el proyecto
* **Diseñar con el usuario**: preguntar a diseñadores y artistas qué necesitan; probar la herramienta con ellos

### Atributos (lo más barato)
```csharp
[Header("Movimiento")]
[SerializeField, Range(0f, 20f)] private float velocidad = 5f;
[SerializeField, Tooltip("Segundos de invulnerabilidad tras recibir daño")] private float invulnerabilidad = 0.5f;
[SerializeField, Min(1)] private int vidaMaxima = 100;
```
* `ContextMenu` para ejecutar un método desde el Inspector; `OnValidate` para validar o derivar valores al editar

### Gizmos
* `OnDrawGizmos` / `OnDrawGizmosSelected`: dibujar radios de detección, caminos, conos de visión en la vista de escena (PR11)

## Clase 2 — Inspectores, ventanas y automatización

* **Código de editor** en una carpeta `Editor` (o un *assembly definition* solo para el editor): no se incluye en el build
* **Custom Inspector** (`[CustomEditor(typeof(...))]`) y **Property Drawer**: cambiar cómo se ve un componente o un tipo de dato
* **EditorWindow**: ventanas propias (por ejemplo, un editor de oleadas de enemigos)
* **MenuItem**: comandos en el menú (`[MenuItem("Herramientas/Validar escena")]`)
* **UI Toolkit** también sirve para construir inspectores y ventanas
* **Automatización del pipeline**: `AssetPostprocessor` para configurar automáticamente lo que se importa (ver Pixel Art PA13), validadores que revisan errores comunes antes del build
* **Deshacer**: registrar los cambios con `Undo.RecordObject` para que Ctrl+Z funcione

```csharp
// Editor/HerramientasEscena.cs
using UnityEditor;
using UnityEngine;

public static class HerramientasEscena
{
    [MenuItem("Herramientas/Contar enemigos en la escena")]
    private static void ContarEnemigos()
    {
        var enemigos = Object.FindObjectsByType<Enemigo>(FindObjectsSortMode.None);
        Debug.Log($"Enemigos en la escena: {enemigos.Length}");
    }
}
```

## Ejemplos resueltos

### Ejemplo resuelto: ¿vale la pena la herramienta?
* Tarea manual: revisar que cada uno de 120 enemigos tenga datos asignados, ≈ 15 min por nivel, 3 veces por semana → **45 min por semana**
* Validador automático: ≈ 2 horas de programación
* Se recupera en menos de 3 semanas, y además encuentra errores que a mano se pasan

### Ejemplo en un equipo
* Un rango (`[Range(0, 20)]`) con tooltip "unidades por segundo" evita que un diseñador ponga 200 y crea que el enemigo está roto

### Contraejemplo
* Una ventana de editor con 30 opciones para un problema que aparece una vez por mes: más tiempo en mantenerla que el que ahorra

## Errores frecuentes
* Herramientas que nadie pidió ni usa
* Código de editor dentro del build (falla al compilar el juego)
* Herramientas que modifican assets sin `Undo` ni confirmación
* Interfaces confusas para quien no programa

## Actividades prácticas
* [Ejercicios de PR14](../ejercicios/consignas/pr14/README.md) · [Resoluciones](../ejercicios/resultados/pr14/README.md)

## Criterios de evaluación
* Problema real del equipo identificado y justificado
* Herramienta usable por quien no programa
* Código de editor correctamente separado

## Bibliografía y material complementario
* [Unity Manual — Extending the Editor](https://docs.unity3d.com/Manual/ExtendingTheEditor.html)
* [Unity Manual — Custom Editors](https://docs.unity3d.com/Manual/editor-CustomEditors.html)
* [Unity — Gizmos](https://docs.unity3d.com/ScriptReference/Gizmos.html)

## Autoevaluación
1. ¿Cuándo vale la pena hacer una herramienta y cuándo no?
2. ¿Por qué el código de editor va en una carpeta `Editor`?
3. ¿Qué atributos usarías para que un diseñador ajuste valores con seguridad?
4. ¿Para qué sirve `Undo.RecordObject`?
5. Proponé una herramienta para un problema concreto de un equipo.

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Vale la pena cuando la tarea se repite mucho, es propensa a errores o la hace alguien que no programa; no, cuando es rara, cambia todo el tiempo o la herramienta costaría más de lo que ahorra.
2. Porque usa la API del editor (`UnityEditor`), que no existe en el juego compilado: si quedara fuera de esa carpeta, el build fallaría.
3. `[Range]` y `[Min]` para limitar valores, `[Tooltip]` con la unidad, `[Header]` para agrupar y `[SerializeField]` para exponer sin hacer público.
4. Para registrar el estado del objeto antes de modificarlo desde una herramienta, de modo que el cambio se pueda deshacer con Ctrl+Z y se marque como modificado.
5. Respuesta abierta. Ejemplo: "los niveles tienen monedas inalcanzables" → una herramienta que marca con un gizmo rojo las monedas a las que el jugador no puede llegar según sus métricas de salto.

</details>
