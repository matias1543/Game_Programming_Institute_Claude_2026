# Resolución — Ejercicio 3: Steering

[Ver consigna](../../../consignas/pr11/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Fórmulas (por agente, cada frame):**
* **Seek**: deseada = normalizar(objetivo − pos) · velMax; fuerza = deseada − vel
* **Arrive**: como seek, pero dentro de un radio de frenado la velocidad deseada baja proporcionalmente a la distancia
* **Flee**: seek al revés
* **Flocking**: separación (alejarse de vecinos muy cercanos), alineación (promedio de velocidades de los vecinos), cohesión (seek al centro de los vecinos); suma ponderada

**Rendimiento:** con 30 agentes, comparar todos con todos está bien; con 1.000, hace falta partición espacial (PR03, PR15).

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using System.Collections.Generic;
using UnityEngine;

public class Agente : MonoBehaviour
{
    public static readonly List<Agente> Todos = new();

    [SerializeField] private float velMax = 5f, fuerzaMax = 10f, radioVecinos = 3f, radioSeparacion = 1f;
    [SerializeField] private float pesoSeparacion = 1.5f, pesoAlineacion = 1f, pesoCohesion = 1f, pesoObjetivo = 0.5f;
    [SerializeField] private Transform objetivo;
    public Vector3 Velocidad { get; private set; }

    private void OnEnable() => Todos.Add(this);
    private void OnDisable() => Todos.Remove(this);

    private Vector3 Seek(Vector3 destino) => (destino - transform.position).normalized * velMax - Velocidad;
    private Vector3 Flee(Vector3 peligro) => -Seek(peligro);

    private Vector3 Arrive(Vector3 destino, float radioFrenado)
    {
        Vector3 hacia = destino - transform.position;
        float d = hacia.magnitude;
        float vel = d < radioFrenado ? velMax * d / radioFrenado : velMax;
        return hacia.normalized * vel - Velocidad;
    }

    private void Update()
    {
        Vector3 sep = Vector3.zero, ali = Vector3.zero, centro = Vector3.zero;
        int vecinos = 0;
        foreach (var otro in Todos)
        {
            if (otro == this) continue;
            Vector3 dif = transform.position - otro.transform.position;
            float d = dif.magnitude;
            if (d > radioVecinos || d < 0.0001f) continue;
            vecinos++;
            if (d < radioSeparacion) sep += dif / (d * d);    // más fuerte cuanto más cerca
            ali += otro.Velocidad;
            centro += otro.transform.position;
        }

        Vector3 fuerza = objetivo ? Arrive(objetivo.position, 4f) * pesoObjetivo : Vector3.zero;
        if (vecinos > 0)
        {
            fuerza += sep.normalized * velMax * pesoSeparacion;
            fuerza += ((ali / vecinos).normalized * velMax - Velocidad) * pesoAlineacion;
            fuerza += Seek(centro / vecinos) * pesoCohesion;
        }

        Velocidad = Vector3.ClampMagnitude(Velocidad + Vector3.ClampMagnitude(fuerza, fuerzaMax) * Time.deltaTime, velMax);
        transform.position += Velocidad * Time.deltaTime;
        if (Velocidad.sqrMagnitude > 0.01f) transform.forward = Velocidad;
    }
}
```

</details>

**Efecto de los pesos (observado):**
* Separación alta: la bandada se abre y los agentes no se tocan; muy alta, se dispersa
* Alineación alta: se mueven como un banco de peces, todos en la misma dirección
* Cohesión alta: forman un grupo compacto que tiende a girar en círculo
* Los tres en 0 excepto el objetivo: todos llegan al mismo punto y se superponen

## Cómo se llega

1. Implementá seek y probalo con un agente
2. Agregá arrive y flee
3. Agregá las tres fuerzas de bandada de a una
4. Variá cada peso y anotá lo que ves

## Errores frecuentes

* No limitar la fuerza ni la velocidad
* Separación que divide por cero
* Explicar los pesos sin haberlos probado

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Seek, arrive y flee | 3 |
| Separación, alineación y cohesión | 3 |
| 30 agentes funcionando | 2 |
| Explicación del efecto de los pesos | 2 |
