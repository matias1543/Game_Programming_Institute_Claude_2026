# Resolución — Ejercicio 3: Versionado

[Ver consigna](../../../consignas/pr12/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Pseudocódigo de migración:**
```
cargar el texto
leer solo la versión (clase mínima con un campo version)
si version == 1: migrar de 1 a 2 (agregar durabilidad = máxima a cada objeto)
si version == 2: ... (migraciones encadenadas)
deserializar con la clase actual
```
**Criterio:** probar con un archivo **real** guardado por la versión anterior, guardado en el repositorio como caso de prueba.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using UnityEngine;

[System.Serializable]
public class SoloVersion { public int version; }

public static class Migraciones
{
    public const int VersionActual = 2;

    public static DatosPartida CargarYMigrar(string json)
    {
        int version = JsonUtility.FromJson<SoloVersion>(json).version;
        if (version > VersionActual)
            throw new System.NotSupportedException($"La partida es de una versión más nueva ({version}).");

        var datos = JsonUtility.FromJson<DatosPartida>(json);

        // Migraciones encadenadas: cada una lleva de N a N + 1
        if (version < 2) MigrarDe1A2(datos);
        // if (version < 3) MigrarDe2A3(datos);

        datos.version = VersionActual;
        return datos;
    }

    private static void MigrarDe1A2(DatosPartida datos)
    {
        // En la versión 2 cada objeto tiene durabilidad. JsonUtility deja 0 en los campos que faltan,
        // así que hay que completar con el valor de diseño.
        foreach (var o in datos.inventario)
        {
            var def = BaseDeObjetos.Buscar(o.id);
            o.durabilidad = def != null ? def.durabilidadMaxima : 100;
        }
    }
}
```

</details>

**Prueba con un archivo viejo real:** antes de cambiar el código, guardar una partida y copiar el JSON a `Tests/Datos/partida_v1.json`; después del cambio, un test carga ese archivo, lo migra y comprueba que la durabilidad de cada objeto sea la máxima y no 0.

## Cómo se llega

1. Guardá una partida real antes de cambiar el código
2. Agregá el campo y subí la versión
3. Escribí la migración de 1 a 2
4. Probá cargando la partida vieja

## Errores frecuentes

* No guardar la versión desde el principio
* Dejar los campos nuevos en 0
* Probar solo con partidas nuevas

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Versión en los datos | 2 |
| Migración de 1 a 2 correcta | 3 |
| Campos faltantes completados (no 0) | 2 |
| Probado con un archivo viejo real | 3 |
