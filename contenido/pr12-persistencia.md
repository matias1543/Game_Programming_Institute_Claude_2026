# PR12 — Persistencia de datos y guardado

> **Departamento:** Programación y Tecnología · **Profesor responsable:** Profesor de Programación de Videojuegos · **Clases:** 2 · **Correlativas:** PR09
>
> **Objetivos de aprendizaje**
> * Decidir qué se guarda y qué se reconstruye
> * Serializar el estado del juego de forma segura y versionada
> * Guardar configuraciones del jugador
>
> **Conocimientos previos:** PR09

## Clase 1 — Qué guardar y cómo

### Decisiones de diseño
* ¿Guardado manual, automático o por puntos de control?
* ¿Cuántas ranuras (*slots*)?
* ¿Qué se guarda? Normalmente el **estado mínimo** para reconstruir la partida: progreso, inventario, posición, estado de objetos del mundo (puertas abiertas, enemigos muertos), no todo el contenido de la escena

### Separar datos de comportamiento
* Cada sistema expone una **clase de datos** serializable con su estado
```csharp
[System.Serializable]
public class DatosPartida
{
    public int version = 1;
    public string escena;
    public float[] posicionJugador = new float[3];
    public int vida;
    public List<DatosObjeto> inventario = new();
    public List<string> puertasAbiertas = new();
}
```
* **Identificadores estables** para los objetos del mundo (un GUID guardado en el componente), no nombres que pueden repetirse

### Formatos
| Formato | Ventaja | Desventaja |
|---|---|---|
| **JSON** (`JsonUtility` o Newtonsoft Json.NET, disponible como paquete de Unity) | Legible, fácil de depurar | Más grande, fácil de editar para hacer trampa |
| **Binario** | Compacto | Difícil de depurar y de versionar |
| **PlayerPrefs** | Simple | Solo para configuraciones chicas, **no** para partidas |

* `JsonUtility` no serializa diccionarios ni propiedades: usar listas y campos, o Json.NET

## Clase 2 — Guardado robusto

* **Ruta**: `Application.persistentDataPath`
* **Escritura segura**: escribir primero en un archivo temporal y después reemplazar el original (si el juego se cierra a mitad de la escritura, no se pierde la partida)
* **Versionado**: guardar un número de versión y **migrar** partidas viejas cuando cambia la estructura (cada actualización del juego puede romper los guardados)
* **Validación**: qué hacer si el archivo está corrupto (respaldo, mensaje claro)
* **Asincronía**: guardar sin congelar el juego en archivos grandes
* **Configuración del jugador** (volúmenes, controles, accesibilidad): archivo separado de las partidas
* **Nube y plataformas**: Steam Cloud y las consolas tienen sus propias reglas (PR20)

## Errores frecuentes
* Guardar referencias a objetos de Unity (no se pueden serializar entre sesiones)
* No versionar el formato
* Escribir directo sobre el único archivo de guardado
* Usar PlayerPrefs para partidas
* Probar el guardado solo con partidas nuevas

## Actividades prácticas
* [Ejercicios de PR12](../ejercicios/consignas/pr12/README.md) · [Resoluciones](../ejercicios/resultados/pr12/README.md)

## Criterios de evaluación
* Estado mínimo bien elegido y reconstrucción correcta
* Escritura segura, versionado y manejo de errores
* Configuración separada de la partida

## Bibliografía y material complementario
* [Unity Manual — JSON Serialization](https://docs.unity3d.com/Manual/JSONSerialization.html)
* [Unity — Application.persistentDataPath](https://docs.unity3d.com/ScriptReference/Application-persistentDataPath.html)
* [Newtonsoft Json para Unity (paquete com.unity.nuget.newtonsoft-json)](https://docs.unity3d.com/Packages/com.unity.nuget.newtonsoft-json@latest)

## Autoevaluación
1. ¿Por qué se guarda el estado mínimo y no toda la escena?
2. ¿Para qué sirve un identificador estable en los objetos del mundo?
3. ¿Qué pasa si cambiás la estructura de datos y no versionás el guardado?
4. ¿Cómo evitás perder la partida si el juego se cierra mientras guarda?
5. ¿Para qué sí y para qué no sirve PlayerPrefs?
