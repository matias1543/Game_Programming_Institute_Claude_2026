# Resolución — Ejercicio 1: Portfolio técnico

[Ver consigna](../../../consignas/pr21/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Criterios:** cada proyecto tiene build jugable, README con arquitectura (diagrama simple), decisiones con alternativas descartadas y el rol propio; la demo técnica está **enfocada** en una sola cosa bien hecha.

### Respuesta de referencia

**Ejemplo de README de un proyecto del portfolio:**
```markdown
# Cueva Cristal — plataformas 2D

**Jugar:** enlace a itch.io · **Rol:** programación de gameplay y herramientas (equipo de 2) · **Tiempo:** 8 semanas

## Arquitectura
Input → ControladorJugador → (eventos) → Feedback, HUD, Audio
Enemigos: datos en ScriptableObjects + máquina de estados con enum
Guardado: JSON con versión y migraciones (ver Assets/Scripts/Guardado)

## Decisiones
| Decisión | Alternativa descartada | Por qué |
|---|---|---|
| Rigidbody2D con gravedad propia | Controlador cinemático con raycasts | Sin pendientes; menos código |
| Eventos de C# para el feedback | Singleton de efectos | El controlador no conoce a la UI ni al audio |

## Qué aprendí
El salto se sentía bien recién al agregar coyote time y buffer (medido en playtest: 3 de 5 jugadores fallaban saltos que "presionaron a tiempo").
```

**Demo técnica enfocada (ejemplo):** "Generación de cuevas con semilla y BFS para garantizar que la salida sea alcanzable", con un video de 30 s y el código separado en un repositorio chico.

## Cómo se llega

1. Elegí los 2 proyectos más terminados
2. Escribí el README de cada uno
3. Elegí una sola cosa para la demo técnica
4. Pedile a alguien que juegue sin explicación

## Errores frecuentes

* Proyectos sin build
* README sin decisiones
* Demo que muestra muchas cosas a medias

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| 2 proyectos con build jugable | 3 |
| README con arquitectura y decisiones | 3 |
| Rol propio claro | 2 |
| Demo técnica enfocada | 2 |
