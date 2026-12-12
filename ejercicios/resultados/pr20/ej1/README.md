# Resolución — Ejercicio 1: Builds multiplataforma

[Ver consigna](../../../consignas/pr20/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Problemas típicos por plataforma:**
* **Web**: el audio no suena hasta el primer clic; la ruta de guardado distinta; tamaño de descarga
* **Android**: resolución y notch (*safe area*), rendimiento, controles táctiles
* **Windows**: pantalla completa y resoluciones, VSync

### Respuesta de referencia

**Ejemplo de documentación:**

| Plataforma | Problema | Causa | Solución |
|---|---|---|---|
| Web | La música no suena al abrir | Los navegadores bloquean el audio hasta una interacción | Pantalla de título con "Hacé clic para empezar" |
| Web | Las partidas no se guardan entre sesiones | `persistentDataPath` usa el almacenamiento del navegador y puede necesitar que se fuerce la escritura | Verificar que se escriba al guardar; probar recargando la página |
| Web | Descarga de 45 MB | Texturas sin comprimir y audio en WAV | Compresión de texturas, audio en Vorbis, compresión Brotli del build |
| Android | El HUD queda debajo del notch | No se usa la zona segura | Ajustar el panel con `Screen.safeArea` |
| Windows | La pantalla completa sale con la resolución del editor | Configuración por defecto | *Fullscreen Window* y resolución nativa en *Player Settings* |

## Cómo se llega

1. Hacé el build de Windows primero
2. Hacé el build web y probalo en un navegador
3. Anotá cada problema y su causa
4. Corregí y volvé a probar

## Errores frecuentes

* Probar el build web abriendo el archivo local (necesita un servidor)
* No documentar la causa
* Saltear la plataforma que falla

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Builds para Windows y Web | 3 |
| Problemas reales documentados | 3 |
| Solución de cada uno | 3 |
| Android o justificación | 1 |
