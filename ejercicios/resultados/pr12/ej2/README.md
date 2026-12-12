# Resolución — Ejercicio 2: Guardado y carga

[Ver consigna](../../../consignas/pr12/ej2.md)

**Escritura segura (fragmento):**
```csharp
public static void Guardar(DatosPartida datos, int ranura)
{
    string ruta = Path.Combine(Application.persistentDataPath, $"partida_{ranura}.json");
    string temporal = ruta + ".tmp";
    File.WriteAllText(temporal, JsonUtility.ToJson(datos, prettyPrint: true));
    if (File.Exists(ruta)) File.Replace(temporal, ruta, ruta + ".bak");
    else File.Move(temporal, ruta);
}
```
* `File.Replace` deja además un respaldo `.bak` de la versión anterior
* Al cargar: si el archivo no existe o falla el parseo, intentar el `.bak` y avisar al jugador
