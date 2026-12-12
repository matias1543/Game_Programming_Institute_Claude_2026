# Resolución — Ejercicio 4: ScriptableObjects

[Ver consigna](../../../consignas/pr09/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Por qué la vida actual no va en el ScriptableObject:** el asset es **compartido** por todos los enemigos de ese tipo (si uno recibe daño, "todos" lo reciben) y en el editor los cambios en Play Mode **quedan guardados** en el asset. El ScriptableObject guarda la **definición** (vida máxima); el componente guarda el **estado** (vida actual).

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using UnityEngine;

[CreateAssetMenu(menuName = "Juego/Datos de enemigo")]
public class DatosEnemigo : ScriptableObject
{
    [Min(1)] public int vidaMaxima = 30;
    [Min(0f)] public float velocidad = 3f;
    [Min(0)] public int danio = 5;
    [Min(0f)] public float rangoAtaque = 1.5f;
    public Color color = Color.white;
}

public class Enemigo : MonoBehaviour
{
    [SerializeField] private DatosEnemigo datos;     // definición compartida
    private int vidaActual;                           // estado propio de cada enemigo

    private void Awake() => vidaActual = datos.vidaMaxima;

    public void RecibirDanio(int cantidad)
    {
        vidaActual = Mathf.Max(0, vidaActual - cantidad);
        if (vidaActual == 0) Destroy(gameObject);
    }
}
```

</details>

**3 variantes solo con datos:**

| Asset | Vida | Velocidad | Daño | Rango |
|---|---|---|---|---|
| `Slime.asset` | 20 | 2 | 3 | 1,0 |
| `Guardia.asset` | 60 | 3 | 8 | 1,5 |
| `Lancero.asset` | 40 | 4 | 6 | 2,5 |

## Cómo se llega

1. Listá los valores de diseño de un enemigo
2. Creá el ScriptableObject con esos campos
3. Creá 3 assets con valores distintos
4. Dejá el estado (vida actual) en el componente

## Errores frecuentes

* Guardar la vida actual en el asset
* Duplicar el prefab por cada variante en lugar de usar datos
* No explicar el problema del Play Mode

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Valores en ScriptableObjects | 3 |
| 3 variantes sin código nuevo | 3 |
| Explicación de la vida actual | 4 |
