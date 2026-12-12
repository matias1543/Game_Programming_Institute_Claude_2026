# Resolución — Ejercicio 2: Ventana de editor

[Ver consigna](../../../consignas/pr14/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Guía:**
* Clase en una carpeta `Editor` que hereda de `EditorWindow`, con `[MenuItem("Herramientas/Enemigos")]` que llama a `GetWindow<VentanaEnemigos>()`
* En `OnGUI` (IMGUI) o `CreateGUI` (UI Toolkit): listar `FindObjectsByType<Enemigo>(FindObjectsSortMode.None)`
* Botón por enemigo: `Selection.activeGameObject = enemigo.gameObject` y `EditorGUIUtility.PingObject`
* Si se modifica algo: `Undo.RecordObject(enemigo, "Cambiar vida")` antes del cambio y `EditorUtility.SetDirty` si hace falta

**Refrescar** la lista cuando cambia la jerarquía (`EditorApplication.hierarchyChanged`).

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
// Archivo en una carpeta llamada Editor
using UnityEditor;
using UnityEngine;

public class VentanaEnemigos : EditorWindow
{
    private Enemigo[] enemigos = new Enemigo[0];
    private Vector2 scroll;

    [MenuItem("Herramientas/Enemigos")]
    private static void Abrir() => GetWindow<VentanaEnemigos>("Enemigos");

    private void OnEnable()
    {
        Refrescar();
        EditorApplication.hierarchyChanged += Refrescar;
    }

    private void OnDisable() => EditorApplication.hierarchyChanged -= Refrescar;

    private void Refrescar()
    {
        enemigos = FindObjectsByType<Enemigo>(FindObjectsSortMode.None);
        Repaint();
    }

    private void OnGUI()
    {
        EditorGUILayout.LabelField($"Enemigos en la escena: {enemigos.Length}", EditorStyles.boldLabel);
        scroll = EditorGUILayout.BeginScrollView(scroll);
        foreach (var e in enemigos)
        {
            if (e == null) continue;
            EditorGUILayout.BeginHorizontal();
            if (GUILayout.Button(e.name, GUILayout.Width(160)))
            {
                Selection.activeGameObject = e.gameObject;
                EditorGUIUtility.PingObject(e.gameObject);
            }
            EditorGUILayout.LabelField(e.Datos != null ? e.Datos.name : "(sin datos)", GUILayout.Width(120));

            EditorGUI.BeginChangeCheck();
            int vida = EditorGUILayout.IntField(e.VidaInicial, GUILayout.Width(60));
            if (EditorGUI.EndChangeCheck())
            {
                Undo.RecordObject(e, "Cambiar vida inicial");   // Ctrl+Z funciona
                e.VidaInicial = Mathf.Max(1, vida);
                EditorUtility.SetDirty(e);
            }
            EditorGUILayout.EndHorizontal();
        }
        EditorGUILayout.EndScrollView();
    }
}
```

</details>

## Cómo se llega

1. Creá la ventana vacía con el menú
2. Listá los enemigos
3. Agregá la selección
4. Agregá la edición con `Undo`

## Errores frecuentes

* Script fuera de la carpeta `Editor` (rompe el build)
* Cambios sin `Undo`
* Lista que no se actualiza

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Ventana desde el menú | 2 |
| Lista con tipo y vida | 3 |
| Selección con un clic | 2 |
| Undo al modificar | 2 |
| Se refresca con la jerarquía | 1 |
