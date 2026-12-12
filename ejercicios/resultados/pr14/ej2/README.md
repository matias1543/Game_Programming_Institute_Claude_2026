# Resolución — Ejercicio 2: Ventana de editor

[Ver consigna](../../../consignas/pr14/ej2.md)

**Guía:**
* Clase en una carpeta `Editor` que hereda de `EditorWindow`, con `[MenuItem("Herramientas/Enemigos")]` que llama a `GetWindow<VentanaEnemigos>()`
* En `OnGUI` (IMGUI) o `CreateGUI` (UI Toolkit): listar `FindObjectsByType<Enemigo>(FindObjectsSortMode.None)`
* Botón por enemigo: `Selection.activeGameObject = enemigo.gameObject` y `EditorGUIUtility.PingObject`
* Si se modifica algo: `Undo.RecordObject(enemigo, "Cambiar vida")` antes del cambio y `EditorUtility.SetDirty` si hace falta

**Refrescar** la lista cuando cambia la jerarquía (`EditorApplication.hierarchyChanged`).
