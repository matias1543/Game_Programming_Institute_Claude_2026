# Resolución — Ejercicio 4: Combate por turnos

[Ver consigna](../../../consignas/pr01/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Pseudocódigo de referencia:**
```
mientras jugador vivo y monstruo vivo:
    mostrar estado
    acción = leer acción válida (atacar / defender / curar si quedan usos)
    resolver acción del jugador
    si monstruo murió: salir
    acción_monstruo = al azar
    resolver acción del monstruo (si el jugador se defendió, daño a la mitad)
    el escudo del jugador se apaga al final del turno
mostrar resultado
```
**Criterios:** el pseudocódigo corresponde al código; las funciones están separadas (`TurnoJugador`, `TurnoMonstruo`, `MostrarEstado`); los usos de curación se respetan.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
var azar = new Random();
int vidaJugador = 100, vidaMonstruo = 80;
int curacionesRestantes = 3;
bool jugadorDefendiendo = false;

while (vidaJugador > 0 && vidaMonstruo > 0)
{
    MostrarEstado();
    TurnoJugador();
    if (vidaMonstruo <= 0) break;
    TurnoMonstruo();
    jugadorDefendiendo = false; // el escudo dura un solo golpe
}

Console.WriteLine(vidaJugador > 0 ? "¡Ganaste!" : "El monstruo te derrotó.");

void MostrarEstado()
{
    Console.WriteLine($"\nVos: {vidaJugador} PV | Monstruo: {vidaMonstruo} PV | Curaciones: {curacionesRestantes}");
}

void TurnoJugador()
{
    while (true)
    {
        Console.Write("Acción (a = atacar, d = defender, c = curar): ");
        string accion = (Console.ReadLine() ?? "").Trim().ToLower();
        if (accion == "a")
        {
            int danio = azar.Next(10, 21);
            vidaMonstruo = Math.Max(0, vidaMonstruo - danio);
            Console.WriteLine($"Golpeás por {danio}.");
            return;
        }
        if (accion == "d")
        {
            jugadorDefendiendo = true;
            Console.WriteLine("Te cubrís.");
            return;
        }
        if (accion == "c" && curacionesRestantes > 0)
        {
            curacionesRestantes--;
            vidaJugador = Math.Min(100, vidaJugador + 25);
            Console.WriteLine("Te curás 25.");
            return;
        }
        Console.WriteLine(accion == "c" ? "No te quedan curaciones." : "Acción no válida.");
    }
}

void TurnoMonstruo()
{
    if (azar.Next(0, 4) == 0)
    {
        Console.WriteLine("El monstruo ruge y no ataca.");
        return;
    }
    int danio = azar.Next(8, 17);
    if (jugadorDefendiendo) danio /= 2;
    vidaJugador = Math.Max(0, vidaJugador - danio);
    Console.WriteLine($"El monstruo te golpea por {danio}.");
}
```

</details>

## Cómo se llega

1. Escribí el pseudocódigo completo antes de abrir el editor
2. Definí las variables de estado: vidas, curaciones, defendiendo
3. Separá en funciones: estado, turno del jugador, turno del monstruo
4. Decidí cuándo se apaga la defensa y probalo

## Errores frecuentes

* La defensa que dura para siempre
* Curar por encima de la vida máxima
* Que el monstruo ataque después de morir

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Pseudocódigo que corresponde al código | 2 |
| Las 3 acciones funcionan | 3 |
| Defensa dura un golpe y curaciones limitadas | 2 |
| Funciones separadas | 2 |
| Resultado final | 1 |
