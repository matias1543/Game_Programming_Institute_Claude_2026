# Glosario

*Términos que se usan en inglés en la industria, con su explicación en español.*

| Término | Definición |
|---|---|
| **A\*** | Algoritmo de búsqueda de caminos que combina el costo recorrido con una estimación de lo que falta |
| **AABB** | Caja alineada con los ejes; la forma de colisión más simple |
| **ADR** | Registro escrito de una decisión de arquitectura y sus motivos |
| **Addressables** | Sistema de Unity para cargar contenido bajo demanda |
| **Assembly definition** | Archivo que separa el código de Unity en ensamblados |
| **Autoridad** (networking) | Quién decide el estado verdadero de algo |
| **Awaitable** | Tipo de Unity 6 para usar `async/await` integrado con el loop del motor |
| **Batching** | Agrupar objetos para dibujarlos con menos draw calls |
| **Behaviour tree** | Árbol de nodos para decidir el comportamiento de un agente |
| **BFS** | Búsqueda en anchura; encuentra el camino con menos pasos |
| **Blueprints** | Programación visual de Unreal Engine |
| **Breakpoint** | Punto donde el depurador detiene la ejecución |
| **Burst** | Compilador de Unity que genera código nativo muy rápido |
| **CI/CD** | Integración y entrega continuas: compilar y probar automáticamente |
| **Componente** | Pieza de comportamiento o datos que se agrega a un objeto |
| **Corrutina** | Función que puede pausarse y continuar en frames siguientes |
| **Coyote time** | Margen para saltar después de dejar el piso |
| **deltaTime** | Tiempo transcurrido desde el frame anterior |
| **Dijkstra** | Búsqueda del camino de menor costo |
| **Draw call** | Pedido de dibujo de la CPU a la GPU |
| **ECS** | Entity Component System: arquitectura orientada a datos |
| **Evento** | Mecanismo para avisar que algo pasó sin saber quién escucha |
| **Fixed timestep** | Paso de tiempo constante para la simulación |
| **Frame** | Cada vuelta del game loop / cada imagen dibujada |
| **Fragment shader** | Programa de la GPU que calcula el color de cada píxel |
| **Game loop** | Ciclo continuo de input, actualización y dibujo |
| **Garbage collector (GC)** | Sistema que libera la memoria que ya no se usa; puede producir pausas |
| **GDScript** | Lenguaje de programación de Godot |
| **Gimbal lock** | Pérdida de un eje de rotación con ángulos de Euler |
| **Gizmos** | Dibujos de ayuda en la vista de escena de Unity |
| **Heurística** | Estimación usada por A* para explorar menos |
| **Hit stop** | Pausa breve en el impacto |
| **Hitbox / hurtbox** | Zona que golpea / zona que recibe el golpe |
| **IL2CPP** | Backend de Unity que convierte el código C# a C++ |
| **Input buffering** | Recordar un input temprano para ejecutarlo apenas sea posible |
| **Interpolación** | Calcular valores intermedios (Lerp; suavizar el dibujo entre pasos de física) |
| **Job System** | Sistema de Unity para ejecutar trabajo en varios núcleos |
| **Latencia** | Demora de los mensajes en la red |
| **Lerp** | Interpolación lineal entre dos valores |
| **LOD** | Niveles de detalle según la distancia |
| **MaterialPropertyBlock** | Cambiar propiedades de un material por objeto sin duplicarlo |
| **MonoBehaviour** | Clase base de los scripts-componente de Unity |
| **NavMesh** | Malla que define dónde pueden caminar los agentes |
| **Netcode for GameObjects** | Solución oficial de multijugador de Unity |
| **Normalizar** | Llevar un vector a magnitud 1 conservando la dirección |
| **O grande** | Notación del crecimiento del costo de un algoritmo |
| **Object pool** | Reutilizar objetos en lugar de crearlos y destruirlos |
| **Overdraw** | Dibujar el mismo píxel muchas veces (transparencias) |
| **Pathfinding** | Búsqueda de caminos |
| **Patrón State** | Una clase por estado con entrada, actualización y salida |
| **Predicción del lado del cliente** | Mostrar el resultado de una acción antes de que confirme el servidor |
| **Prefab** | Objeto guardado como asset reutilizable |
| **Producto cruz** | Vector perpendicular a otros dos |
| **Producto punto** | Medida de cuán alineados están dos vectores |
| **Profiler** | Herramienta para medir el rendimiento |
| **Pull request** | Pedido para integrar cambios, con revisión |
| **Quaternion** | Representación de rotaciones sin gimbal lock |
| **Raycast** | Rayo que consulta qué objetos atraviesa |
| **Render pipeline** | Proceso con que el motor dibuja (URP, HDRP) |
| **Rigidbody** | Componente que pone a un objeto bajo la física |
| **Rollback** | Volver atrás y re-simular cuando llega un input distinto del predicho |
| **RPC** | Llamada a una función en otra máquina |
| **ScriptableObject** | Asset de datos de Unity |
| **Semilla (seed)** | Valor inicial que hace reproducible una secuencia aleatoria |
| **Serialización** | Convertir datos a un formato guardable (JSON, binario) |
| **Shader** | Programa que corre en la GPU |
| **Singleton** | Instancia única con acceso global; usar con cuidado |
| **Sobreingeniería** | Complejidad que no resuelve un problema real |
| **Steering** | Comportamientos de movimiento (seek, flee, arrive, flocking) |
| **Struct / class** | Tipo por valor / tipo por referencia |
| **Tunneling** | Objeto rápido que atraviesa una pared entre dos pasos de física |
| **UI Toolkit / uGUI** | Sistemas de interfaz de Unity |
| **Utility AI** | IA que elige la acción con mayor puntaje según la situación |
| **Vector** | Magnitud con dirección |
| **Vertex shader** | Programa de la GPU que transforma los vértices |
| **YAGNI** | "No lo vas a necesitar": no construir para problemas inexistentes |
