# Resolución — Ejercicio 1: Game loop con paso fijo

[Ver consigna](../../../consignas/pr19/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Pseudocódigo:** ver el game loop completo en la teoría de PR19. Para la prueba, simular 5 segundos con dibujo a 20, 60 y 144 fps y comparar la altura de la pelota en t = 5 s: con paso fijo debe ser **idéntica** (la simulación siempre avanza de a `paso_fijo`); solo cambia la suavidad del dibujo.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
// Consola: la física avanza con paso fijo; el "dibujo" ocurre a distintos fps
const double PasoFijo = 1.0 / 50.0;
const int PasosObjetivo = 250;          // 5 s de simulación

foreach (int fpsDibujo in new[] { 20, 60, 144 })
{
    double y = 10.0, vy = 0.0, yAnterior = y;
    double acumulador = 0.0;
    double dtFrame = 1.0 / fpsDibujo;
    int pasos = 0, frames = 0;

    // Se compara después de la misma cantidad de pasos: la suma de muchos dtFrame
    // en punto flotante puede quedar apenas por debajo de 5 s y perder el último paso
    while (pasos < PasosObjetivo)
    {
        acumulador += dtFrame;
        frames++;
        while (acumulador >= PasoFijo && pasos < PasosObjetivo)
        {
            yAnterior = y;
            vy -= 9.81 * PasoFijo;
            y += vy * PasoFijo;
            if (y < 0.0) { y = -y; vy = -vy * 0.8; }   // rebote con pérdida
            acumulador -= PasoFijo;
            pasos++;
        }
        double alfa = acumulador / PasoFijo;
        double yDibujada = yAnterior + (y - yAnterior) * alfa;   // interpolación para dibujar
        _ = yDibujada;
    }
    Console.WriteLine($"Dibujo a {fpsDibujo,3} fps: {frames} frames dibujados, altura después de {pasos} pasos = {y:F6}");
}
// Las tres líneas muestran la misma altura (3,026895): la física no depende del dibujo; solo cambia cuántos frames se dibujaron
```

</details>

## Cómo se llega

1. Implementá el acumulador con un paso fijo
2. Simulá la pelota solo en el paso fijo
3. Agregá la interpolación para dibujar
4. Corré a 3 framerates y compará

## Errores frecuentes

* Usar el tiempo del frame en la física
* No guardar el estado anterior para interpolar
* Comparar a tiempos distintos

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Loop con paso fijo y acumulador | 3 |
| Interpolación para dibujar | 2 |
| Pelota que cae y rebota | 2 |
| Demostración con 3 framerates | 3 |
