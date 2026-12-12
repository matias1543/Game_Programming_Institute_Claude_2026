# Resolución — Ejercicio 3: Validador

[Ver consigna](../../../consignas/pr14/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Pseudocódigo:**
```
[MenuItem("Herramientas/Validar escena")]
errores = []
para cada Enemigo en la escena:
    si datos == null: errores.Add($"{nombre}: sin datos")
    si puntosPatrulla vacío: errores.Add(...)
para cada componente que implementa IInteractuable:
    si no tiene Collider: errores.Add(...)
mostrar errores en la consola con el objeto como contexto (clic para seleccionarlo)
```
**Justificación:** estos errores se descubren tarde (en un playtest o en el build) y cuestan más que la herramienta.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
// Archivo en una carpeta llamada Editor
using System.Collections.Generic;
using UnityEditor;
using UnityEngine;

public static class ValidadorEscena
{
    [MenuItem("Herramientas/Validar escena")]
    private static void Validar()
    {
        var errores = new List<(string mensaje, Object objeto)>();

        foreach (var e in Object.FindObjectsByType<Enemigo>(FindObjectsSortMode.None))
        {
            if (e.Datos == null) errores.Add(($"{e.name}: sin datos asignados", e));
            var patrulla = e.GetComponent<EnemigoPatrulla>();
            if (patrulla != null && (patrulla.Puntos == null || patrulla.Puntos.Length == 0))
                errores.Add(($"{e.name}: sin puntos de patrulla", e));
        }

        foreach (var mb in Object.FindObjectsByType<MonoBehaviour>(FindObjectsSortMode.None))
            if (mb is IInteractuable && mb.GetComponent<Collider>() == null)
                errores.Add(($"{mb.name}: interactuable sin collider", mb));

        foreach (var (mensaje, objeto) in errores) Debug.LogError(mensaje, objeto);   // clic en el log selecciona el objeto

        EditorUtility.DisplayDialog("Validar escena",
            errores.Count == 0 ? "Sin errores." : $"{errores.Count} errores. Ver la consola.", "OK");
    }
}
```

</details>

**Por qué vale la pena:** cada uno de estos errores solo aparece al jugar y llegar a ese enemigo u objeto; con 200 objetos en un nivel, nadie los revisa a mano. El validador tarda un segundo y se puede correr antes de cada commit o en el CI (PR20).

## Cómo se llega

1. Listá los errores que te pasaron en el proyecto
2. Escribí una verificación por error
3. Mostrá los mensajes con el objeto como contexto
4. Corrélo en una escena con errores a propósito

## Errores frecuentes

* Mensajes sin el objeto (hay que buscarlo a mano)
* Verificaciones que no se probaron
* Justificación genérica

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Comando de menú | 2 |
| Detecta los 3 tipos de error | 4 |
| Mensaje que lleva al objeto | 2 |
| Justificación para un equipo | 2 |
