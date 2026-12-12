# PR03 — Algoritmos y estructuras de datos para juegos

> **Departamento:** Programación y Tecnología · **Profesor responsable:** Profesor de Arquitectura de Software · **Clases:** 3 · **Correlativas:** PR02
>
> **Objetivos de aprendizaje**
> * Estimar el costo de un algoritmo con la notación O grande
> * Elegir la estructura de datos adecuada para cada problema de un juego
> * Implementar búsquedas en grillas y grafos (BFS, Dijkstra) como base del pathfinding
>
> **Conocimientos previos:** PR02

## Clase 1 — Complejidad y estructuras básicas

### Complejidad (O grande)
* Describe cómo crece el costo de un algoritmo cuando crece la cantidad de datos (*n*)

| Notación | Nombre | Ejemplo en un juego |
|---|---|---|
| O(1) | Constante | Leer un elemento de un arreglo por índice; buscar en un diccionario |
| O(log n) | Logarítmica | Búsqueda binaria en una lista ordenada |
| O(n) | Lineal | Recorrer todos los enemigos |
| O(n log n) | | Ordenar una lista |
| O(n²) | Cuadrática | Comparar cada enemigo con todos los demás (colisiones ingenuas) |

* **En juegos importa mucho**: a 60 fps hay ≈ 16,6 ms por frame para **todo**. Un O(n²) con 1.000 objetos son 1.000.000 de comparaciones por frame

### Estructuras de datos

| Estructura | Fuerte en | Débil en | Uso típico |
|---|---|---|---|
| **Arreglo** `T[]` | Acceso por índice, memoria contigua | Tamaño fijo | Grillas, buffers |
| **Lista** `List<T>` | Acceso por índice, agregar al final | Quitar del medio (O(n)) | Enemigos activos |
| **Diccionario** `Dictionary<K,V>` | Buscar por clave O(1) | Orden | Objetos por ID, inventario |
| **Conjunto** `HashSet<T>` | ¿Está o no está? O(1) | Orden | Celdas visitadas |
| **Cola** `Queue<T>` | Primero en entrar, primero en salir | Acceso al medio | Turnos, BFS, eventos |
| **Pila** `Stack<T>` | Último en entrar, primero en salir | Acceso al medio | Deshacer, menús anidados |
| **Cola de prioridad** `PriorityQueue<T,P>` | Sacar el de menor prioridad | — | Dijkstra, A* |

## Clase 2 — Búsqueda en grillas y grafos

* Un mapa de tiles es un **grafo**: cada celda es un nodo conectado con sus vecinas
* **BFS** (búsqueda en anchura): encuentra el camino **más corto en cantidad de pasos** cuando todos los pasos cuestan lo mismo

```
BFS(inicio, objetivo):
    cola = [inicio]
    vino_de = { inicio: ninguno }
    mientras cola no esté vacía:
        actual = sacar de la cola
        si actual == objetivo: reconstruir el camino con vino_de y terminar
        para cada vecino transitable de actual:
            si vecino no está en vino_de:
                vino_de[vecino] = actual
                agregar vecino a la cola
    no hay camino
```

* **Dijkstra**: como BFS, pero con **costos distintos** por celda (pantano = 3, camino = 1). Usa una cola de prioridad
* **A\***: Dijkstra + una **heurística** (estimación de la distancia que falta) para explorar menos. Lo implementamos en PR11

## Clase 3 — Otras técnicas frecuentes

* **Partición espacial**: dividir el mundo en una grilla de celdas (*spatial hashing*) para comparar cada objeto solo con los de su celda y las vecinas → convierte O(n²) en casi O(n)
* **Ordenamiento**: `List<T>.Sort` con un comparador (ordenar por distancia, por prioridad de dibujo)
* **Aleatoriedad**: `System.Random` con **semilla** (*seed*) para que una generación sea reproducible; mezcla de Fisher–Yates para barajar
* **Generación procedural básica**: *random walk* para cuevas, autómatas celulares para terreno

## Ejemplos resueltos

### Ejemplo resuelto: elegir con números
1.000 enemigos verifican si están cerca de cada otro enemigo, a 60 fps:
* Todos contra todos: 1.000 × 1.000 = 1.000.000 comparaciones por frame → 60 millones por segundo
* Con una grilla de celdas donde cada enemigo revisa ≈ 20 vecinos: 1.000 × 20 = 20.000 por frame (**50 veces menos**)

### Ejemplo en un juego
* Los juegos de estrategia en tiempo real calculan caminos para cientos de unidades; muchos usan una búsqueda compartida (un *flow field*: un mapa de direcciones hacia el objetivo calculado una vez) en lugar de un A* por unidad

### Contraejemplo
* Ordenar la lista entera de enemigos por distancia cada frame para quedarse con el primero: O(n log n) cuando un recorrido de O(n) alcanza

## Errores frecuentes
* Buscar con `List.Contains` o `Find` dentro de un loop (O(n²) escondido)
* Quitar elementos de una lista mientras se la recorre con `foreach`
* Optimizar antes de medir (PR15)
* No usar semillas y no poder reproducir un bug de la generación procedural

## Actividades prácticas
* [Ejercicios de PR03](../ejercicios/consignas/pr03/README.md) · [Resoluciones](../ejercicios/resultados/pr03/README.md)

## Criterios de evaluación
* Estructura elegida y justificada por las operaciones que se necesitan
* Complejidad estimada correctamente
* Algoritmos correctos en los casos límite (sin camino, inicio = objetivo)

## Bibliografía y material complementario
* [Red Blob Games — Introduction to A*](https://www.redblobgames.com/pathfinding/a-star/introduction.html) (BFS, Dijkstra y A* con visualizaciones interactivas)
* [Red Blob Games — Grids and graphs](https://www.redblobgames.com/pathfinding/grids/graphs.html)
* Libro: *Grokking Algorithms* — Aditya Bhargava (introducción visual)
* [Documentación de las colecciones de .NET](https://learn.microsoft.com/es-es/dotnet/standard/collections/)

## Autoevaluación
1. ¿Por qué un algoritmo O(n²) es un problema con 1.000 objetos a 60 fps?
2. ¿Qué estructura usarías para las celdas ya visitadas en una búsqueda? ¿Por qué?
3. Escribí el pseudocódigo de BFS.
4. ¿Qué diferencia hay entre BFS y Dijkstra?
5. ¿Para qué sirve usar una semilla en la generación procedural?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Porque 1.000² = 1.000.000 de operaciones por frame, 60 millones por segundo, dentro de un presupuesto de 16,6 ms por frame que comparte con todo lo demás.
2. Un `HashSet` (o un arreglo de `bool` del tamaño de la grilla): consultar si una celda ya fue visitada es O(1), mientras que en una lista es O(n).
3. ```
cola = [inicio]; vinoDe = {inicio: ninguno}
mientras la cola no esté vacía:
    actual = sacar de la cola
    si actual == meta: reconstruir el camino con vinoDe
    para cada vecino transitable de actual:
        si vecino no está en vinoDe:
            vinoDe[vecino] = actual
            agregar vecino a la cola
no hay camino
```
4. BFS encuentra el camino con **menos pasos** (todos cuestan lo mismo); Dijkstra encuentra el de **menor costo** cuando los movimientos tienen costos distintos, usando una cola de prioridad.
5. Para que la misma semilla genere siempre el mismo resultado: reproducir bugs, compartir niveles ("semilla del día") y testear.

</details>
