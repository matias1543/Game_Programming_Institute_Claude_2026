# Resolución — Ejercicio 2: Elegir estructuras

[Ver consigna](../../../consignas/pr03/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

| Caso | Estructura | Por qué |
|---|---|---|
| Inventario | `Dictionary<string, int>` (ID → cantidad) o lista de espacios si importa la posición | Búsqueda O(1); la lista si la UI tiene casilleros |
| Cola de turnos | `Queue<Personaje>` (o `PriorityQueue` si hay velocidad/iniciativa) | Primero en entrar, primero en salir |
| Deshacer | `Stack<Comando>` | Lo último hecho se deshace primero |
| Logros | `HashSet<string>` | ¿Está desbloqueado? O(1), sin duplicados |
| Eventos por tiempo | `PriorityQueue<Evento, float>` | Sacar siempre el más próximo |

### Respuesta de referencia

La tabla de la sección anterior es la respuesta completa. Detalle de la cola de turnos con iniciativa:
```csharp
var turnos = new PriorityQueue<string, int>();
turnos.Enqueue("Ana", -18);      // prioridad negativa: mayor iniciativa sale primero
turnos.Enqueue("Ogro", -9);
turnos.Enqueue("Arquera", -14);
while (turnos.TryDequeue(out var quien, out _)) Console.WriteLine(quien); // Ana, Arquera, Ogro
```

## Cómo se llega

1. Para cada caso, escribí la operación más frecuente
2. Elegí la estructura que hace esa operación más rápido
3. Verificá que no haya un requisito oculto (orden, duplicados, posición en pantalla)

## Errores frecuentes

* Usar `List` para todo
* Pila para la cola de turnos (sale primero el último)
* No justificar

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| 5 estructuras correctas | 5 |
| Justificación por operación frecuente | 4 |
| Mención de alternativas | 1 |
