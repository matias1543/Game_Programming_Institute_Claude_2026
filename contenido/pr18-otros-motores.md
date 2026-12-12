# PR18 — Otros motores: Godot y Unreal

> **Departamento:** Programación y Tecnología · **Profesores responsables:** Profesor especializado en Godot y Profesor especializado en Unreal Engine · **Clases:** 3 · **Correlativas:** PR09
>
> **Objetivos de aprendizaje**
> * Reconocer que los conceptos (game loop, componentes, física, eventos) se transfieren entre motores
> * Programar lo básico en Godot (GDScript) y en Unreal (Blueprints y C++)
> * Elegir un motor según el proyecto, no por costumbre
>
> **Conocimientos previos:** PR09

## Clase 1 — Godot

* Motor libre y de código abierto (licencia MIT), liviano, muy usado en indies y en 2D
* **Escenas y nodos**: todo es un árbol de **nodos**; una escena es un conjunto de nodos reutilizable (equivale a un prefab)
* **GDScript**: lenguaje propio parecido a Python; también admite C#
* **Señales**: el sistema de eventos integrado
```gdscript
extends CharacterBody2D

signal murio

@export var velocidad := 200.0
var vida := 3

func _physics_process(delta: float) -> void:
	var dir := Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	velocity = dir * velocidad
	move_and_slide()

func recibir_danio(cantidad: int) -> void:
	vida -= cantidad
	if vida <= 0:
		murio.emit()
		queue_free()
```
* Equivalencias con Unity:

| Unity | Godot |
|---|---|
| GameObject + componentes | Nodo (con hijos) |
| Prefab | Escena (`.tscn`) |
| `Update` / `FixedUpdate` | `_process` / `_physics_process` |
| `event` / UnityEvent | Señales |
| ScriptableObject | Resource (`.tres`) |

## Clase 2 — Unreal Engine

* Motor de Epic Games, fuerte en 3D de alta fidelidad; usado en AAA y también en indies
* **Licencia**: gratis para desarrollar; cobra regalías sobre ingresos a partir de cierto umbral (**consultar los términos vigentes** en el sitio de Epic)
* **Actors y Components**: equivalentes a GameObject y componentes
* **Blueprints**: programación visual completa (se pueden hacer juegos enteros)
* **C++**: para sistemas centrales y rendimiento. Macros `UCLASS`, `UPROPERTY`, `UFUNCTION` para exponer el código al editor y a Blueprints
* **Gameplay Framework**: clases con roles definidos (`GameMode`, `PlayerController`, `Pawn`/`Character`, `GameState`, `PlayerState`)
* Patrón habitual: **C++ para la base, Blueprints para el contenido** y los ajustes de diseño

```cpp
// Fragmento: un actor con vida expuesta al editor y a Blueprints
UCLASS()
class MIJUEGO_API ABarril : public AActor
{
    GENERATED_BODY()

public:
    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Vida")
    float Vida = 50.f;

    UFUNCTION(BlueprintCallable, Category = "Vida")
    void RecibirDanio(float Cantidad);
};
```

## Clase 3 — Elegir motor

| Criterio | Unity | Godot | Unreal |
|---|---|---|---|
| 2D | Muy bueno | Muy bueno | Posible, menos habitual |
| 3D de alta fidelidad | Bueno (HDRP) | En crecimiento | Excelente |
| Lenguaje | C# | GDScript / C# | C++ / Blueprints |
| Licencia | Comercial con planes (consultar condiciones vigentes) | Libre (MIT) | Regalías sobre ingresos altos (consultar) |
| Plataformas | Muy amplias, incluido mobile | Amplias; consolas mediante terceros | Amplias |
| Comunidad y assets | Enorme | Creciente | Enorme |

* Preguntas para decidir: ¿2D o 3D? ¿Qué sabe el equipo? ¿A qué plataformas apunta? ¿Qué escala de proyecto?
* **Lo que importa es transferible**: matemática, patrones, arquitectura, IA, optimización

## Ejemplos resueltos

### Ejemplo resuelto: el mismo evento en tres motores
| | Unity (C#) | Godot (GDScript) | Unreal (Blueprints) |
|---|---|---|---|
| Declarar | `public event Action OnMuerte;` | `signal muerte` | *Event Dispatcher* `OnMuerte` |
| Emitir | `OnMuerte?.Invoke();` | `muerte.emit()` | *Call* OnMuerte |
| Escuchar | `vida.OnMuerte += Morir;` | `vida.muerte.connect(morir)` | *Bind Event to* OnMuerte |

La idea es la misma: quien emite no conoce a quien escucha.

### Contraejemplo
* Elegir motor porque "es el que usan los estudios grandes" para un juego 2D de un mes hecho por una persona

## Errores frecuentes
* Programar en otro motor "como en Unity" sin aprender sus convenciones
* Elegir motor por moda
* En Unreal, empezar por C++ sin conocer Blueprints y el Gameplay Framework

## Actividades prácticas
* [Ejercicios de PR18](../ejercicios/consignas/pr18/README.md) · [Resoluciones](../ejercicios/resultados/pr18/README.md)

## Criterios de evaluación
* Uso de las convenciones de cada motor
* Comparación argumentada entre motores

## Bibliografía y material complementario
* [Documentación de Godot (en español)](https://docs.godotengine.org/es/stable/)
* [Documentación de Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine)
* [Epic Developer Community — cursos](https://dev.epicgames.com/community/unreal-engine/learning)
* GDQuest — tutoriales de Godot

## Autoevaluación
1. ¿Qué equivale a un prefab en Godot?
2. ¿Qué son las señales?
3. ¿Para qué sirven las macros `UPROPERTY` y `UFUNCTION`?
4. ¿Qué se suele hacer en C++ y qué en Blueprints?
5. ¿Qué motor elegirías para un juego 2D chico y por qué?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Una **escena** guardada (`.tscn`) que se puede instanciar dentro de otras escenas.
2. El sistema de eventos de Godot: un nodo emite una señal y otros nodos conectados a ella reaccionan, sin que el emisor los conozca.
3. Exponen variables y funciones de C++ al sistema de reflexión del motor: así se ven en el editor, se serializan, se pueden usar desde Blueprints y participan de la recolección de basura.
4. En C++: sistemas base, lógica que necesita rendimiento y estructuras reutilizables. En Blueprints: comportamiento específico de niveles, prototipos y ajustes que hacen diseñadores.
5. Respuesta abierta. Ejemplo: Godot, porque su 2D es nativo y liviano, es libre y sin regalías, y para un proyecto chico alcanza; o Unity, si ya se conoce y se necesita web o consolas.

</details>
