# Resolución — Ejercicio 2: Guardado y carga

[Ver consigna](../../../consignas/pr12/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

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

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using System.IO;
using UnityEngine;

public static class SistemaGuardado
{
    public const int Ranuras = 3;

    private static string Ruta(int ranura) => Path.Combine(Application.persistentDataPath, $"partida_{ranura}.json");

    public static void Guardar(DatosPartida datos, int ranura)
    {
        datos.fechaGuardado = System.DateTime.Now.ToString("o");
        string ruta = Ruta(ranura);
        string temporal = ruta + ".tmp";
        File.WriteAllText(temporal, JsonUtility.ToJson(datos, true));
        if (File.Exists(ruta)) File.Replace(temporal, ruta, ruta + ".bak");   // reemplazo atómico con copia
        else File.Move(temporal, ruta);
    }

    public static bool Existe(int ranura) => File.Exists(Ruta(ranura));

    public static DatosPartida Cargar(int ranura)
    {
        string ruta = Ruta(ranura);
        foreach (string intento in new[] { ruta, ruta + ".bak" })
        {
            if (!File.Exists(intento)) continue;
            try
            {
                var datos = JsonUtility.FromJson<DatosPartida>(File.ReadAllText(intento));
                if (datos != null) return datos;
            }
            catch (System.Exception e)
            {
                Debug.LogWarning($"No se pudo leer {intento}: {e.Message}");
            }
        }
        return null;     // ranura vacía o archivos dañados
    }

    public static void Borrar(int ranura)
    {
        if (File.Exists(Ruta(ranura))) File.Delete(Ruta(ranura));
    }
}
```

</details>

**Prueba de la escritura segura:** cortá el juego (cerrar el proceso) en medio de un guardado simulado con un `Thread.Sleep` entre la escritura del temporal y el reemplazo: la partida anterior tiene que seguir cargando. En WebGL, `persistentDataPath` usa el almacenamiento del navegador y `File.Replace` puede no estar disponible: probarlo en esa plataforma.

## Cómo se llega

1. Guardá y cargá una ranura sin escritura segura
2. Agregá el archivo temporal y el reemplazo
3. Agregá las 3 ranuras
4. Probá con un archivo vacío o dañado

## Errores frecuentes

* Escribir directamente sobre el archivo bueno
* No manejar archivos dañados
* Ruta que no funciona en otras plataformas

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Guardar y cargar JSON en persistentDataPath | 3 |
| Escritura segura con temporal | 3 |
| 3 ranuras | 2 |
| Manejo de archivos dañados o vacíos | 2 |
