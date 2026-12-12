# Resolución — Ejercicio 2: Motor mínimo

[Ver consigna](../../../consignas/pr19/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Criterios:** el motor tiene loop con paso fijo, input, sprites, colisión AABB y entidades; el documento final identifica concretamente qué resuelve Unity (editor, serialización, importación de assets, física, herramientas) y cuánto tiempo costaría hacerlo a mano.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
// Esqueleto con MonoGame (paquete MonoGame.Framework.DesktopGL)
using System.Collections.Generic;
using Microsoft.Xna.Framework;
using Microsoft.Xna.Framework.Graphics;
using Microsoft.Xna.Framework.Input;

public class Entidad
{
    public Vector2 Posicion, Velocidad;
    public Point Tamanio;
    public Color Color = Color.White;
    public Rectangle Caja => new((int)Posicion.X, (int)Posicion.Y, Tamanio.X, Tamanio.Y);
    public virtual void Actualizar(float dt) => Posicion += Velocidad * dt;
}

public class MotorMinimo : Game
{
    private readonly GraphicsDeviceManager graficos;
    private SpriteBatch lote;
    private Texture2D pixel;
    private readonly List<Entidad> entidades = new();
    private Entidad jugador;

    public MotorMinimo()
    {
        graficos = new GraphicsDeviceManager(this);
        IsFixedTimeStep = true;                                  // paso fijo del framework
        TargetElapsedTime = System.TimeSpan.FromSeconds(1.0 / 60.0);
    }

    protected override void LoadContent()
    {
        lote = new SpriteBatch(GraphicsDevice);
        pixel = new Texture2D(GraphicsDevice, 1, 1);
        pixel.SetData(new[] { Color.White });
        jugador = new Entidad { Posicion = new Vector2(100, 100), Tamanio = new Point(24, 24), Color = Color.Orange };
        entidades.Add(jugador);
        entidades.Add(new Entidad { Posicion = new Vector2(400, 200), Tamanio = new Point(32, 32), Color = Color.Gold });
    }

    protected override void Update(GameTime tiempo)
    {
        float dt = (float)tiempo.ElapsedGameTime.TotalSeconds;
        var k = Keyboard.GetState();
        jugador.Velocidad = new Vector2(
            (k.IsKeyDown(Keys.D) ? 1 : 0) - (k.IsKeyDown(Keys.A) ? 1 : 0),
            (k.IsKeyDown(Keys.S) ? 1 : 0) - (k.IsKeyDown(Keys.W) ? 1 : 0)) * 200f;

        foreach (var e in entidades) e.Actualizar(dt);
        entidades.RemoveAll(e => e != jugador && e.Caja.Intersects(jugador.Caja));   // colisión AABB: recoger
        base.Update(tiempo);
    }

    protected override void Draw(GameTime tiempo)
    {
        GraphicsDevice.Clear(Color.Black);
        lote.Begin(samplerState: SamplerState.PointClamp);
        foreach (var e in entidades) lote.Draw(pixel, e.Caja, e.Color);
        lote.End();
        base.Draw(tiempo);
    }
}
// Program.cs: using var juego = new MotorMinimo(); juego.Run();
```

</details>

**Ejemplo de lo que se extrañó de Unity:**

| Qué | Por qué | Tiempo estimado a mano |
|---|---|---|
| Editor de escenas | Cada posición se escribe en código y se recompila | Semanas para uno básico |
| Inspector y serialización | Ajustar un valor obliga a recompilar | Días |
| Física con resolución de colisiones | `Intersects` solo detecta; separar objetos es trabajo propio | Días |
| Importación de assets | Hay que pasar cada imagen por la *content pipeline* | Horas por tipo de asset |

## Cómo se llega

1. Hacé la ventana y el loop
2. Agregá input y dibujo
3. Agregá entidades y colisión
4. Hacé el juego y escribí el documento

## Errores frecuentes

* Querer hacer un motor general
* Colisión sin separar ni reaccionar
* Documento genérico

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Loop, input y sprites | 3 |
| Colisión AABB | 2 |
| Escena con entidades y juego de una pantalla | 3 |
| Documento de lo que se extrañó | 2 |
