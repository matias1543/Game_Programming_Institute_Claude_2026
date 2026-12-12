# Resolución — Ejercicio 2: Elegir estructuras

[Ver consigna](../../../consignas/pr03/ej2.md)

| Caso | Estructura | Por qué |
|---|---|---|
| Inventario | `Dictionary<string, int>` (ID → cantidad) o lista de espacios si importa la posición | Búsqueda O(1); la lista si la UI tiene casilleros |
| Cola de turnos | `Queue<Personaje>` (o `PriorityQueue` si hay velocidad/iniciativa) | Primero en entrar, primero en salir |
| Deshacer | `Stack<Comando>` | Lo último hecho se deshace primero |
| Logros | `HashSet<string>` | ¿Está desbloqueado? O(1), sin duplicados |
| Eventos por tiempo | `PriorityQueue<Evento, float>` | Sacar siempre el más próximo |
