# Resolución — Ejercicio 1: Qué guardar

[Ver consigna](../../../consignas/pr12/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Ejemplo (juego de una pantalla):** guardar puntaje, vida, inventario (IDs y cantidades), posición del jugador, enemigos muertos (IDs), objetos recogidos (IDs). **No** se guardan: la geometría del nivel, los prefabs, los valores de diseño (están en los assets).

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using System;
using System.Collections.Generic;

[Serializable]
public class DatosPartida
{
    public int version = 1;
    public string fechaGuardado;          // ISO 8601, para mostrar en la ranura
    public float tiempoJugado;

    // Jugador
    public float posX, posY, posZ;
    public int vida;
    public int puntaje;

    // Inventario: IDs de las definiciones (ScriptableObject) y cantidades
    public List<ObjetoGuardado> inventario = new();

    // Mundo: solo lo que cambió respecto del nivel diseñado
    public List<string> enemigosMuertos = new();
    public List<string> objetosRecogidos = new();
    public string escenaActual;
}

[Serializable]
public class ObjetoGuardado
{
    public string id;
    public int cantidad;
}
```

</details>

| Se guarda | No se guarda (se reconstruye) |
|---|---|
| Posición, vida y puntaje del jugador | La geometría del nivel |
| Inventario como IDs y cantidades | Los sprites y modelos de los objetos |
| IDs de enemigos muertos y objetos recogidos | La vida máxima y el daño de cada enemigo (están en sus ScriptableObjects) |
| Escena actual y tiempo jugado | Los enemigos vivos (están en la escena) |

Cada enemigo y objeto del nivel necesita un **ID único y estable** (un `string` asignado en el editor), porque los nombres o el orden pueden cambiar.

## Cómo se llega

1. Jugá tu juego y anotá todo lo que cambia
2. Separá lo que viene del diseño de lo que hizo el jugador
3. Diseñá la clase con tipos serializables
4. Asigná IDs estables a lo que hay que referenciar

## Errores frecuentes

* Guardar referencias a objetos de Unity
* Guardar todo el nivel
* IDs basados en el nombre o el orden

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Lista de lo que se guarda | 3 |
| Lista de lo que se reconstruye | 2 |
| Clase de datos serializable | 3 |
| IDs estables en lugar de referencias | 2 |
