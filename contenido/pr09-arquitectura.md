# PR09 — Arquitectura y patrones

> **Departamento:** Programación y Tecnología · **Profesor responsable:** Profesor de Arquitectura de Software · **Clases:** 5 · **Correlativas:** PR03, PR06
>
> **Objetivos de aprendizaje**
> * Organizar el código de un juego con componentes de responsabilidad única
> * Usar máquinas de estado, eventos, comandos, object pooling y datos (ScriptableObjects)
> * Decidir **cuándo un patrón aporta valor y cuándo es sobreingeniería**
> * Aplicar principios SOLID cuando ayudan, sin convertirlos en dogma
>
> **Conocimientos previos:** PR03, PR06
>
> **Nota del departamento:** esta materia no es un catálogo de patrones para usar todos. Es una caja de herramientas: cada herramienta tiene un problema que resuelve y un costo. El mejor código de un juego chico suele ser **simple y directo**

## Clase 1 — Principios: simple primero

### Qué problema resuelve la arquitectura
* Que el juego se pueda **cambiar** sin romper todo: los diseñadores van a pedir cambios todo el tiempo
* Que varias personas puedan trabajar sin pisarse
* Que los bugs sean fáciles de encontrar

### Principios
* **Responsabilidad única**: un componente hace una cosa (Vida, Movimiento, Ataque), no "Enemigo hace todo"
* **Bajo acoplamiento**: los componentes se conocen lo menos posible
* **Datos separados del código**: los valores de diseño viven en assets editables, no en constantes
* **SOLID** cuando ayuda: responsabilidad única y abierto/cerrado se aplican mucho; la inversión de dependencias con contenedores e interfaces para todo suele ser exceso en un juego chico
* **YAGNI** ("no lo vas a necesitar"): no construir flexibilidad para problemas que todavía no existen

### Señales de sobreingeniería
* Interfaces con una sola implementación "por si algún día..."
* Fábricas de fábricas, capas que solo pasan datos
* Para agregar un enemigo hay que tocar 6 archivos
* El sistema genérico tardó más que hacer los 3 casos concretos

### Señales de que falta estructura
* Un `GameManager` de miles de líneas
* Copiar y pegar el mismo código en varios enemigos
* Un cambio en la UI rompe el combate

## Clase 2 — Máquinas de estado

* **Problema**: el comportamiento depende del estado (quieto, caminando, saltando, atacando) y los `if` anidados se vuelven inmanejables
* **Opciones de menor a mayor complejidad**:

| Opción | Cuándo sí | Cuándo no |
|---|---|---|
| `enum` + `switch` | Pocos estados (≤ 5), lógica corta | Estados con mucha lógica propia |
| Patrón **State** (una clase por estado con `Entrar`, `Actualizar`, `Salir`) | Muchos estados con lógica propia; transiciones claras | Personajes simples (es sobreingeniería) |
| Máquinas jerárquicas / Animator / behaviour trees (PR11) | IA compleja, estados que comparten sub-estados | Casi siempre en juegos chicos |

```csharp
// Versión simple: alcanza para la mayoría de los enemigos de un juego chico
private enum Estado { Patrulla, Persecucion, Ataque }
private Estado estado;

private void Update()
{
    switch (estado)
    {
        case Estado.Patrulla:    Patrullar();    break;
        case Estado.Persecucion: Perseguir();    break;
        case Estado.Ataque:      Atacar();       break;
    }
}
```

## Clase 3 — Eventos y comunicación entre sistemas

* **Problema**: cuando el jugador recibe daño, tienen que enterarse la UI, el audio, la cámara y las estadísticas. Si el jugador llama a cada uno, queda acoplado a todo
* **Observer / eventos**: el jugador publica "recibí daño" y quien quiera escucha

| Opción | Cuándo sí | Cuándo no |
|---|---|---|
| `event Action` de C# en el componente | Relaciones cercanas (la UI escucha al jugador) | Muchos emisores y receptores lejanos |
| **UnityEvent** | Conexiones configuradas por diseñadores en el Inspector | Lógica crítica de rendimiento |
| **Canal de eventos** con ScriptableObject | Sistemas lejanos que no deben conocerse (audio, logros) | Cuando un evento simple alcanza |
| **Bus de eventos global** | Juegos grandes con muchos sistemas | Juegos chicos (dificulta seguir el flujo) |

* **Costo de los eventos**: el flujo del programa se vuelve menos visible ("¿quién reacciona a esto?"). Documentar quién emite y quién escucha
* **Siempre desuscribirse** en `OnDisable` / `OnDestroy`

## Clase 4 — Datos: ScriptableObjects, prefabs y configuración

* **ScriptableObject**: asset de datos editable en el Inspector, compartido por muchos objetos
```csharp
[CreateAssetMenu(menuName = "Juego/Datos de enemigo")]
public class DatosEnemigo : ScriptableObject
{
    public int vidaMaxima = 50;
    public float velocidad = 3f;
    public int danio = 10;
}
```
* **Usos**: estadísticas de enemigos y armas, configuración del juego, tablas de botín, canales de eventos
* **Ventaja**: diseñadores balancean sin tocar código; un mismo dato se reutiliza
* **Cuidado**: en el editor, los cambios en Play Mode **persisten** en el asset; no usarlos para estado que cambia en la partida (la vida actual va en el componente, no en el ScriptableObject)
* **Alternativas**: JSON/CSV exportados desde la planilla de balance (Game Design GD10)

## Clase 5 — Otros patrones frecuentes

| Patrón | Problema que resuelve | Cuándo sí | Cuándo no |
|---|---|---|---|
| **Object Pool** | Crear/destruir muchos objetos genera basura y tirones | Proyectiles, partículas, enemigos que aparecen seguido | Objetos que se crean pocas veces |
| **Command** | Representar acciones como objetos | Deshacer, repeticiones, input remapeable, turnos | Acciones simples de tiempo real |
| **Singleton** | Acceso global a un único servicio | Muy pocos servicios realmente únicos (audio global), con cuidado | Como forma rápida de conectar todo (acopla, dificulta testear) |
| **Service Locator** | Acceso a servicios sin singleton duro | Proyectos medianos con varios servicios | Juegos chicos |
| **Flyweight** | Muchos objetos con datos repetidos | Datos compartidos (ScriptableObjects) | — |
| **Component** | Separar responsabilidades | Siempre (es el modelo de Unity) | — |

* Unity incluye un pool listo: `UnityEngine.Pool.ObjectPool<T>`
```csharp
using UnityEngine;
using UnityEngine.Pool;

public class Arma : MonoBehaviour
{
    [SerializeField] private Bala prefabBala;
    private ObjectPool<Bala> pool;

    private void Awake()
    {
        pool = new ObjectPool<Bala>(
            createFunc: () => Instantiate(prefabBala),
            actionOnGet: b => b.gameObject.SetActive(true),
            actionOnRelease: b => b.gameObject.SetActive(false),
            actionOnDestroy: b => Destroy(b.gameObject),
            defaultCapacity: 20, maxSize: 100);
    }

    public void Disparar()
    {
        Bala bala = pool.Get();
        bala.Inicializar(transform.position, transform.forward, pool);
    }
}
// La bala llama a pool.Release(this) al chocar o al salir de pantalla
```

## Ejemplos resueltos

### Ejemplo resuelto: elegir el patrón por el problema
| Problema concreto | Patrón | Por qué ese |
|---|---|---|
| La barra de vida, el audio y el shake necesitan enterarse del daño | Observer (eventos) | La vida no conoce a quien escucha |
| 20 balas por segundo generan tirones | Object pool | Elimina crear y destruir |
| Un jefe con 6 fases y lógica propia en cada una | State | Cada fase en su clase |
| Deshacer en el editor de niveles | Command | Cada acción sabe deshacerse |

### Ejemplo en un juego
* Muchos juegos con mucho contenido (cartas, objetos, enemigos) definen cada elemento como **datos** y usan el mismo código para todos: agregar una carta nueva no requiere programar

### Contraejemplo
* `GameManager` singleton que maneja puntaje, audio, UI, guardado, enemigos y escenas: todo depende de él y cualquier cambio rompe algo lejano

## Errores frecuentes
* Aplicar patrones "porque es buena práctica" sin un problema concreto
* Singletons para todo
* Estado de la partida guardado en ScriptableObjects
* Eventos sin desuscripción
* Arquitectura diseñada antes de tener el prototipo validado (en un prototipo, la velocidad importa más)

## Actividades prácticas
* [Ejercicios de PR09](../ejercicios/consignas/pr09/README.md) · [Resoluciones](../ejercicios/resultados/pr09/README.md)
* Plantilla: [registro de decisión de arquitectura (ADR)](../plantillas/adr.md)

## Criterios de evaluación
* Cada patrón usado responde a un problema concreto y está justificado
* No hay sobreingeniería ni falta de estructura
* Datos de diseño separados del código

## Bibliografía y material complementario
* Nystrom, R. — *Game Programming Patterns* ([gratis en línea](https://gameprogrammingpatterns.com/))
* Unity — *Level up your code with game programming patterns* (e-book gratuito de Unity)
* Unity — *Create modular game architecture in Unity with ScriptableObjects* (e-book gratuito de Unity)
* Unite Austin 2017 — Ryan Hipple, *Game Architecture with Scriptable Objects* (charla)

## Autoevaluación
1. Dá dos señales de sobreingeniería y dos de falta de estructura.
2. ¿Cuándo alcanza un `enum` con `switch` y cuándo conviene el patrón State?
3. ¿Qué costo tienen los eventos?
4. ¿Por qué no se guarda la vida actual en un ScriptableObject?
5. ¿Qué problema resuelve un object pool? ¿Cuándo no hace falta?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Sobreingeniería: interfaces con una sola implementación "por si acaso"; capas de abstracción que nadie usa. Falta de estructura: `if` anidados con muchos estados; una clase que hace todo (o copiar y pegar el mismo código en varios lugares).
2. Alcanza con `enum` + `switch` cuando hay pocos estados con poca lógica; conviene State cuando los estados son muchos, tienen mucha lógica propia o el comportamiento va a crecer.
3. El flujo se vuelve menos visible (es difícil seguir quién reacciona), hay que acordarse de desuscribirse y el orden de los receptores no está garantizado.
4. Porque el asset es compartido: si un enemigo baja su vida, cambia para todos los de ese tipo; y en el editor los cambios en Play Mode quedan guardados en el asset.
5. Evita crear y destruir muchos objetos (basura de memoria y tirones del GC). No hace falta cuando los objetos son pocos o se crean raramente.

</details>
