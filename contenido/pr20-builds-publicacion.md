# PR20 — Builds, plataformas y publicación técnica

> **Departamento:** Programación y Tecnología (con Producción y Gestión) · **Profesor responsable:** Profesor de Programación de Videojuegos · **Clases:** 2 · **Correlativas:** PR15, PR16
>
> **Objetivos de aprendizaje**
> * Generar builds para distintas plataformas y resolver sus problemas típicos
> * Versionar y automatizar los builds
> * Conocer los requisitos técnicos de publicar en PC, web y mobile
>
> **Conocimientos previos:** PR15, PR16

## Clase 1 — Builds y plataformas

* **Build Profiles** (Unity 6): configuración por plataforma (Windows, macOS, Linux, Web, Android, iOS)
* **Desarrollo vs. release**: los builds de desarrollo permiten conectar el profiler y ver logs; los de release son los que recibe el jugador
* **Scripting backend**: Mono o IL2CPP (compila a C++; requerido en varias plataformas y en general más rápido)
* **Compilación condicional** por plataforma:
```csharp
#if UNITY_ANDROID
    // código específico de Android
#elif UNITY_WEBGL
    // código específico de web
#endif
```
* **Particularidades**:
  * **Web**: tamaño de descarga, el audio solo arranca después de que el jugador interactúa, sin hilos en algunos casos, memoria limitada
  * **Mobile**: rendimiento, batería, resoluciones y notch, input táctil, ciclo de vida (la app pasa a segundo plano)
  * **Consolas**: requieren ser desarrollador registrado de cada fabricante y cumplir requisitos de certificación
* **Resoluciones y relaciones de aspecto**: probar en varias; UI que se adapta (*anchors*, *safe area*)

## Clase 2 — Versionado, automatización y publicación

* **Versión** del juego visible (por ejemplo, `1.2.0`) y vinculada al commit
* **Automatización (CI/CD)**: compilar y testear automáticamente en cada cambio
  * **GitHub Actions** con **GameCI** (acciones de la comunidad para Unity)
  * **Unity Build Automation** (servicio de Unity)
* **Publicar en itch.io**: subir builds (con **butler**, la herramienta de línea de comandos de itch.io)
* **Publicar en Steam**: Steamworks SDK (logros, guardado en la nube), subida de builds con SteamPipe. Requiere una cuenta de desarrollador con pago por aplicación (**consultar las condiciones vigentes**)
* **Checklist técnico de lanzamiento**: build de release, sin logs de debug, guardado probado, opciones de video y audio, manejo de errores, reporte de crashes, versión visible

## Ejemplos resueltos

### Ejemplo resuelto: versionado semántico
* `0.3.0` → `0.3.1`: se corrige un bug del guardado (parche)
* `0.3.1` → `0.4.0`: se agrega un nivel nuevo (funcionalidad)
* `0.9.2` → `1.0.0`: lanzamiento
* El número aparece en el menú del juego: cuando alguien reporta un bug, se sabe en qué versión pasó

### Ejemplo en un equipo
* Con un build automático en cada push, la persona que hace playtest siempre descarga la última versión sin pedírsela a nadie

### Contraejemplo
* Subir un build de desarrollo a la tienda: más lento, con logs y con la consola de debug abierta para cualquiera

## Errores frecuentes
* Probar solo en el editor y descubrir los problemas en el build
* Builds sin versión ("¿qué versión tiene el testeador?")
* Dejar el modo de desarrollo activado en el build final
* Ignorar el tamaño del build en web y mobile

## Actividades prácticas
* [Ejercicios de PR20](../ejercicios/consignas/pr20/README.md) · [Resoluciones](../ejercicios/resultados/pr20/README.md)

## Criterios de evaluación
* Builds funcionando en al menos dos plataformas
* Versionado y proceso de build reproducible
* Checklist de lanzamiento completo

## Bibliografía y material complementario
* [Unity Manual — Build Profiles](https://docs.unity3d.com/Manual/build-profiles.html)
* [GameCI](https://game.ci/)
* [itch.io — butler](https://itch.io/docs/butler/)
* [Steamworks — documentación](https://partner.steamgames.com/doc/home)

## Autoevaluación
1. ¿Qué diferencia hay entre un build de desarrollo y uno de release?
2. ¿Qué es IL2CPP?
3. Nombrá dos particularidades de los builds para web.
4. ¿Qué ventaja tiene automatizar los builds?
5. ¿Qué incluirías en un checklist técnico de lanzamiento?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. El de **desarrollo** incluye información de depuración, permite conectar el Profiler y mostrar logs; el de **release** está optimizado, sin herramientas de debug, para los jugadores.
2. Un backend de compilación de Unity que convierte el código intermedio de C# a C++ y lo compila a código nativo: mejor rendimiento y requerido en algunas plataformas (iOS, web, consolas).
3. El audio no suena hasta la primera interacción del usuario; el guardado usa el almacenamiento del navegador; el tamaño de descarga importa mucho; hay limitaciones de hilos y memoria.
4. Que cualquiera obtiene un build actualizado sin pasos manuales, se detectan a tiempo los errores de compilación y tests, y el proceso es reproducible.
5. Build de release, versión visible, sin logs de debug, guardado probado, opciones de audio y video, controles explicados, rendimiento medido en el hardware mínimo, página de la tienda completa.

</details>
