# PR01 — Fundamentos de programación con C#

> **Departamento:** Programación y Tecnología · **Profesor responsable:** Profesor de Programación de Videojuegos · **Clases:** 6 · **Correlativas:** PR00
>
> **Objetivos de aprendizaje**
> * Pensar un problema como una secuencia de pasos (algoritmo) antes de escribir código
> * Usar variables, tipos, operadores, condicionales, ciclos y funciones en C#
> * Trabajar con colecciones básicas (arreglos y listas)
> * Leer errores del compilador y usar el depurador
>
> **Conocimientos previos:** ninguno
>
> **Nota del departamento:** si ya programás, podés rendir la [suficiencia](evaluacion-diagnostica.md#parte-c--práctica--examen-de-suficiencia-domiciliaria-hasta-4-h). Si nunca programaste, esta es la materia más importante del nivel 1: no la apures. Escribí código todos los días, aunque sean 20 minutos

## Clase 1 — Qué es programar

### Definición
* **Programar** es describir, con un lenguaje sin ambigüedades, los pasos que una computadora tiene que seguir para resolver un problema
* Un **algoritmo** es esa secuencia de pasos. Se puede escribir en castellano (pseudocódigo) antes que en código

### Qué problema resuelve
* La computadora hace exactamente lo que le decimos, no lo que queremos. Escribir primero el algoritmo evita pelearse con el lenguaje y con el problema al mismo tiempo

### Herramientas
* **.NET SDK** (gratis) y un editor: **Visual Studio Community**, **JetBrains Rider** (gratis para uso no comercial) o **Visual Studio Code** con la extensión C# Dev Kit
* Primer programa de consola:
```bash
dotnet new console -n Hola
cd Hola
dotnet run
```
```csharp
// Program.cs
Console.WriteLine("¡Hola, juego!");
```

### Pseudocódigo
```
pedir el nombre del jugador
mostrar "Bienvenido, " + nombre
vidas = 3
mientras vidas > 0:
    ...
```

## Clase 2 — Variables, tipos y operadores

* Una **variable** guarda un valor con un **tipo**:

| Tipo | Ejemplo | Uso en juegos |
|---|---|---|
| `int` | `int vidas = 3;` | Contadores, vidas, monedas |
| `float` | `float velocidad = 5.5f;` | Posiciones, tiempos, velocidades (Unity usa `float`) |
| `double` | `double precision = 0.1;` | Cálculos que necesitan precisión |
| `bool` | `bool enElPiso = true;` | Estados sí/no |
| `string` | `string nombre = "Ada";` | Texto |
| `char` | `char tecla = 'w';` | Un carácter |

* Operadores: aritméticos (`+ - * / %`), comparación (`== != < > <= >=`), lógicos (`&& || !`)
* **División entera**: `7 / 2` da `3` (los dos son `int`). `7 / 2f` da `3.5`
* **`var`**: el compilador deduce el tipo (`var puntos = 0;` es `int`)
* **Constantes**: `const int VidasMaximas = 5;`

### Ejemplos resueltos

### Ejemplo resuelto: del problema al código
**Problema:** "El jugador recupera 10 de vida por segundo mientras está quieto, sin pasar la vida máxima".
1. **Datos:** vida, vidaMaxima, estaQuieto, segundos transcurridos
2. **Pseudocódigo:**
```
si estaQuieto:
    vida = mínimo(vida + 10 * segundos, vidaMaxima)
```
3. **Código:**
```csharp
if (estaQuieto) vida = Math.Min(vida + 10f * segundos, vidaMaxima);
```
4. **Casos de prueba:** vida 50, máximo 100, 2 s → 70 · vida 95, 1 s → 100 (no 105) · en movimiento → no cambia

### Ejemplo en un juego
* En un roguelike por turnos, el loop del juego es literalmente un `while (jugadorVivo)` que espera la acción del jugador, resuelve los turnos de los enemigos y redibuja: lo mismo que el combate de consola de este módulo

### Contraejemplo
```csharp
int porcentaje = vida / vidaMaxima * 100;   // con vida 50 y máximo 100 da 0
```
La división entre enteros descarta los decimales **antes** de multiplicar. Correcto: `vida * 100 / vidaMaxima` o `(float)vida / vidaMaxima * 100f`.

## Errores frecuentes
* Olvidar la `f` en los `float` (`float x = 0.5;` no compila)
* Comparar `float` con `==` (por errores de redondeo `0.1f + 0.2f == 0.3f` puede ser falso)
* Confundir `=` (asignar) con `==` (comparar)

## Clase 3 — Condicionales

```csharp
if (vida <= 0)
{
    Console.WriteLine("Game Over");
}
else if (vida < 20)
{
    Console.WriteLine("¡Cuidado!");
}
else
{
    Console.WriteLine("Todo bien");
}
```

* **`switch`** para muchos casos sobre un mismo valor:
```csharp
switch (opcion)
{
    case "atacar": Atacar(); break;
    case "huir":   Huir();   break;
    default:       Console.WriteLine("Opción inválida"); break;
}
```
* **Expresión switch** (C# moderno):
```csharp
string rango = puntos switch
{
    >= 1000 => "Oro",
    >= 500  => "Plata",
    _       => "Bronce"
};
```

## Clase 4 — Ciclos

* `while`: mientras se cumpla una condición (el **loop del juego** es, en el fondo, un `while`)
* `for`: un número conocido de repeticiones
* `foreach`: recorrer una colección

```csharp
// Loop de un juego por turnos en consola
bool jugando = true;
while (jugando)
{
    Console.Write("Acción (a = atacar, s = salir): ");
    string? entrada = Console.ReadLine();
    if (entrada == "s") jugando = false;
    // ... resolver el turno ...
}
```

### Errores frecuentes
* Loops infinitos (la condición nunca cambia)
* Errores de "uno de más o de menos" (*off-by-one*): `for (int i = 0; i <= lista.Count; i++)` se pasa del final

## Clase 5 — Funciones

* Una **función** (método) agrupa pasos con un nombre, recibe parámetros y puede devolver un valor
```csharp
static int CalcularDanio(int ataque, int defensa)
{
    int danio = ataque - defensa;
    return Math.Max(danio, 1); // como mínimo 1
}
```
* **Buenas prácticas**: nombres que digan qué hace, una responsabilidad por función, funciones cortas
* **Parámetros por valor y por referencia**: los tipos simples se copian; los objetos se pasan por referencia (lo vemos en PR02)
* **Ámbito** (*scope*): una variable existe solo dentro del bloque `{ }` donde se declaró

## Clase 6 — Colecciones y depuración

### Arreglos y listas
```csharp
int[] puntajes = new int[5];          // tamaño fijo
var nombres = new List<string>();     // tamaño variable
nombres.Add("Ada");
nombres.Remove("Ada");
int cantidad = nombres.Count;
```
* **Arreglo bidimensional** para grillas (tableros, mapas):
```csharp
char[,] mapa = new char[10, 10];
mapa[2, 3] = '#';
```

### Leer errores y depurar
* **Error de compilación**: el código no es válido (leer el mensaje y la línea)
* **Excepción en ejecución**: el código es válido pero falla (`IndexOutOfRangeException`, `NullReferenceException`)
* **Error lógico**: no falla, pero hace otra cosa. El más difícil
* **Depurador**: poner un *breakpoint*, ejecutar paso a paso, mirar los valores de las variables. Es más rápido que llenar todo de `Console.WriteLine`

## Errores frecuentes
* Escribir mucho código sin ejecutarlo (probar cada pocas líneas)
* Copiar código sin entender cada línea
* Nombres como `x`, `a2`, `cosa`
* No leer el mensaje de error completo

## Actividades prácticas
* [Ejercicios de PR01](../ejercicios/consignas/pr01/README.md) · [Resoluciones](../ejercicios/resultados/pr01/README.md) (modo examen: intentá primero)

## Criterios de evaluación
* El programa resuelve el problema y maneja entradas inválidas
* Código legible: nombres claros, funciones con una responsabilidad
* Uso adecuado de tipos y colecciones
* Capacidad de explicar cada línea
* Escala de 1 a 10 según las [rúbricas](evaluacion.md)

## Bibliografía y material complementario
* [Documentación oficial de C# (Microsoft Learn, en español)](https://learn.microsoft.com/es-es/dotnet/csharp/)
* [Tutoriales interactivos de C# para principiantes (Microsoft Learn)](https://learn.microsoft.com/es-es/dotnet/csharp/tour-of-csharp/tutorials/)
* Libro: *The C# Player's Guide* — RB Whitaker (introducción con enfoque en juegos)
* [Exercism — pista de C#](https://exercism.org/tracks/csharp) (ejercicios con corrección)

## Autoevaluación
1. ¿Qué es un algoritmo? Escribí uno en pseudocódigo para "abrir una puerta con llave".
2. ¿Cuánto da `7 / 2` y cuánto `7 / 2f`? ¿Por qué?
3. ¿Qué diferencia hay entre `while` y `for`?
4. Escribí una función que reciba la vida y el daño, y devuelva la vida nueva sin bajar de 0.
5. ¿Qué tres tipos de errores hay y cuál es el más difícil de encontrar?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Una secuencia finita de pasos precisos para resolver un problema. Ejemplo:
```
si no tengo la llave: buscar la llave
meter la llave en la cerradura
girar la llave
si la puerta no abre: probar girar al otro lado
empujar la puerta
```
2. `7 / 2` = **3** (división entera: los dos son `int` y se descarta la parte decimal); `7 / 2f` = **3,5** (al ser uno `float`, la división es de punto flotante).
3. `while` repite mientras una condición sea verdadera, sin saber cuántas veces; `for` se usa cuando se conoce la cantidad de repeticiones (o se recorre con un contador).
4. ```csharp
int AplicarDanio(int vida, int danio) => Math.Max(0, vida - danio);
```
5. De **sintaxis** (no compila), de **ejecución** (se detiene con una excepción) y **lógicos** (corre pero hace algo incorrecto). Los lógicos son los más difíciles: no hay ningún aviso.

</details>
