# Resolución — Ejercicio 1: Godot

[Ver consigna](../../../consignas/pr18/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Equivalencias esperadas:** escena = prefab; nodo raíz con script = componente principal; señales = eventos; `@export` = `[SerializeField]`; `_physics_process` = `FixedUpdate`; *groups* = etiquetas/capas lógicas; `Resource` = ScriptableObject.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código de Godot (abrir después de intentarlo)</summary>

```gdscript
# jugador.gd — nodo raíz CharacterBody2D
extends CharacterBody2D

signal recogio_objetivo

@export var velocidad := 200.0
@export var fuerza_salto := 400.0
var gravedad: float = ProjectSettings.get_setting("physics/2d/default_gravity")

func _physics_process(delta: float) -> void:   # equivale a FixedUpdate
    if not is_on_floor():
        velocity.y += gravedad * delta
    if Input.is_action_just_pressed("saltar") and is_on_floor():
        velocity.y = -fuerza_salto
    velocity.x = Input.get_axis("izquierda", "derecha") * velocidad
    move_and_slide()

# objetivo.gd — nodo raíz Area2D
# extends Area2D
# func _on_body_entered(body):        # señal body_entered conectada en el editor
#     if body.is_in_group("jugador"):
#         body.recogio_objetivo.emit()
#         queue_free()
```

</details>

**Equivalencias encontradas:**

| Unity | Godot 4 |
|---|---|
| Prefab | Escena (`.tscn`) instanciable |
| GameObject con componentes | Árbol de nodos (cada nodo hace una cosa) |
| `MonoBehaviour` | Script adjunto a un nodo |
| `[SerializeField]` | `@export` |
| `Update` / `FixedUpdate` | `_process` / `_physics_process` |
| Eventos de C# | Señales |
| Tags | Grupos |
| ScriptableObject | `Resource` |
| `Destroy(gameObject)` | `queue_free()` |

## Cómo se llega

1. Hacé el tutorial oficial de Godot si nunca lo usaste
2. Recreá solo lo mínimo de tu juego
3. Anotá cada equivalencia mientras la encontrás
4. Probá el clon de punta a punta

## Errores frecuentes

* Querer replicar todo el juego
* Equivalencias sin ejemplo
* Buscar un `MonoBehaviour` en Godot

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Clon con movimiento, enemigo y objetivo | 4 |
| Uso de escenas, nodos y señales | 3 |
| Tabla de equivalencias | 3 |
