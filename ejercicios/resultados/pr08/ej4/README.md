# Resolución — Ejercicio 4: Juice

[Ver consigna](../../../consignas/pr08/ej4.md)

**Guía:**
* El controlador expone eventos: `OnAterrizar(float velocidadImpacto)`, `OnSaltar`
* Un componente `FeedbackJugador` se suscribe y dispara hit stop, shake, partículas y sonido según la velocidad
* **Hit stop** con `Time.timeScale = 0` y espera con tiempo **no escalado** (`WaitForSecondsRealtime`); restaurar siempre (también si el objeto se destruye)
* Accesibilidad: una opción global que el componente de shake consulta
