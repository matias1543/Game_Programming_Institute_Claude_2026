# Resolución — Ejercicio 2: Componentes reutilizables

[Ver consigna](../../../consignas/pr06/ej2.md)

**Fragmento del Oscilador:**
```csharp
public class Oscilador : MonoBehaviour
{
    [SerializeField] private float amplitud = 0.5f;
    [SerializeField] private float frecuencia = 1f;
    private Vector3 inicio;

    private void Awake() => inicio = transform.localPosition;

    private void Update()
    {
        float desplazamiento = Mathf.Sin(Time.time * frecuencia * 2f * Mathf.PI) * amplitud;
        transform.localPosition = inicio + Vector3.up * desplazamiento;
    }
}
```
**Criterio clave:** cada componente hace **una** cosa y se combinan sin conocerse.
