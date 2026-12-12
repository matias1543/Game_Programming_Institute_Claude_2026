# Resolución — Ejercicio 3: Publicación

[Ver consigna](../../../consignas/pr20/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Checklist mínimo:** build de release; versión visible en el menú; sin logs de debug; guardado probado (nuevo y cargado); opciones de audio y video; controles explicados; página de itch.io con capturas, descripción, controles y requisitos.

### Respuesta de referencia

<details>
<summary>Respuesta completa: comandos (abrir después de intentarlo)</summary>

```bash
# Subir el build web a itch.io con butler
butler login
butler push build/WebGL usuario/mi-juego:html5 --userversion 0.3.0
butler push build/Windows usuario/mi-juego:windows --userversion 0.3.0
butler status usuario/mi-juego
```

</details>

**Versión visible en el juego:**
```csharp
texto.text = $"v{Application.version}";   // Application.version se define en Player Settings
```

**Checklist completado de ejemplo:** build de release ✓ · versión 0.3.0 en el menú ✓ · sin logs de debug ✓ · guardado probado (nueva partida y cargada) ✓ · opciones de audio y video ✓ · controles en la pantalla de pausa ✓ · página con 4 capturas, descripción, controles y requisitos ✓

## Cómo se llega

1. Completá el checklist antes de subir
2. Creá la página en itch.io
3. Subí con butler
4. Probá el juego desde la página

## Errores frecuentes

* Subir un build de desarrollo
* Página sin controles
* Versión que no coincide con la subida

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Publicado en itch.io con butler | 3 |
| Versión visible en el juego | 2 |
| Página completa | 3 |
| Checklist técnico | 2 |
