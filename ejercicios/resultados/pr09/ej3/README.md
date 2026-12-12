# Resolución — Ejercicio 3: Eventos

[Ver consigna](../../../consignas/pr09/ej3.md)

**Diseño esperado:**
* `Vida` expone `event Action<int, int> OnVidaCambio` (actual, máxima) y `event Action<DatosDanio> OnDanio`
* `BarraVida`, `SonidoDanio`, `ShakeDanio` y `Estadisticas` se suscriben en `OnEnable` y se desuscriben en `OnDisable`
* Tabla en el README: evento → emisor → receptores

**Alternativa válida:** canal de eventos con ScriptableObject si los receptores están en otra escena o son sistemas globales.
