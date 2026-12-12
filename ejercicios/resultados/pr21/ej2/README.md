# Resolución — Ejercicio 2: Prueba técnica simulada

[Ver consigna](../../../consignas/pr21/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**1. Más cercano en un cono (pseudocódigo):**
```
mejor = ninguno; mejorDist2 = infinito
para cada enemigo:
    hacia = enemigo - origen
    d2 = hacia.sqrMagnitude
    si d2 > alcance²: seguir
    si dot(adelante, hacia.normalized) < cos(angulo/2): seguir
    si d2 < mejorDist2: mejor = enemigo; mejorDist2 = d2
devolver mejor
```
**2. Problemas del código de la diagnóstica:** búsqueda global cada frame, basura por el arreglo devuelto, raíz cuadrada innecesaria, `Destroy` frecuente, falta de capas.

**3. Guardado de granja:** estado mínimo (día, dinero, inventario, parcelas con cultivo y días de crecimiento, animales con estado), JSON versionado, escritura segura, guardado al dormir (diseño) para simplificar.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
// 1. Más cercano dentro de un cono
public static Transform MasCercanoEnCono(Transform origen, IReadOnlyList<Transform> enemigos, float anguloTotal, float alcance)
{
    float cosLimite = Mathf.Cos(anguloTotal * 0.5f * Mathf.Deg2Rad);
    float alcance2 = alcance * alcance;
    Transform mejor = null;
    float mejorD2 = float.MaxValue;

    foreach (var e in enemigos)
    {
        if (e == null) continue;
        Vector3 hacia = e.position - origen.position;
        float d2 = hacia.sqrMagnitude;
        if (d2 > alcance2 || d2 >= mejorD2 || d2 < 0.0001f) continue;          // descartar lo barato primero
        if (Vector3.Dot(origen.forward, hacia / Mathf.Sqrt(d2)) < cosLimite) continue;
        mejor = e;
        mejorD2 = d2;
    }
    return mejor;
}
```

</details>

**2. Problemas del código de la diagnóstica (`FindGameObjectsWithTag` y `Distance` en `Update`):**
* Busca todos los objetos con la etiqueta **cada frame**: recorre la escena y crea un arreglo nuevo (basura)
* `Vector3.Distance` calcula una raíz cuadrada por enemigo; para comparar alcanza `sqrMagnitude`
* No contempla que no haya enemigos (`null`) ni que se destruyan en medio
* **Corrección:** registrar los enemigos en una lista al aparecer y quitarlos al morir; comparar distancias al cuadrado; si son muchos, partición espacial (PR15)

**3. Guardado de un juego de granja (diseño):**
* **Datos:** versión, día y estación, dinero, inventario (IDs y cantidades), parcelas (posición, cultivo, días de crecimiento, regada), animales (ID, tipo, cariño, producido hoy), edificios construidos, relaciones con personajes, eventos vistos
* **No se guarda:** precios base, tiempos de crecimiento, diálogos (están en los datos de diseño)
* **Cuándo:** al dormir (así lo hacen muchos juegos del género: una sola ventana de guardado evita estados a medias)
* **Cómo:** JSON con escritura segura (temporal + reemplazo) y migraciones por versión
* **Riesgo principal:** que un cultivo o animal referencie un ID que se borró en una actualización → al cargar, descartar lo desconocido y registrar una advertencia

## Cómo se llega

1. Leé los 3 puntos y repartí el tiempo
2. Resolvé primero lo que sabés
3. Explicá cada decisión mientras la tomás
4. Revisá al final casos límite

## Errores frecuentes

* Gastar las 3 horas en el punto 1
* Código sin explicación
* Diseño de guardado sin versiones

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Función del cono correcta y eficiente | 4 |
| Problemas del código identificados con corrección | 3 |
| Diseño del guardado completo | 3 |
