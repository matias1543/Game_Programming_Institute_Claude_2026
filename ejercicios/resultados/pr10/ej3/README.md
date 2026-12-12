# Resolución — Ejercicio 3: Inventario

[Ver consigna](../../../consignas/pr10/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Modelo (sin MonoBehaviour, testeable):**
```
clase Espacio: Definicion (ScriptableObject) o vacío, Cantidad
clase Inventario:
    espacios[12]
    Agregar(def, cantidad) -> sobrante:
        si def es apilable: completar pilas existentes hasta el máximo
        ocupar espacios vacíos con lo que quede
        devolver lo que no entró
    Quitar(def, cantidad) -> bool (falso si no hay suficiente, sin quitar nada)
    evento OnCambio
```
**Vista:** un componente de UI que escucha `OnCambio` y redibuja los 12 casilleros.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using System;
using UnityEngine;

[CreateAssetMenu(menuName = "Juego/Objeto")]
public class DefinicionObjeto : ScriptableObject
{
    public string id;
    public string nombre;
    public Sprite icono;
    [Min(1)] public int maxPila = 1;        // 1 = no apilable
}

[Serializable]
public class Espacio
{
    public DefinicionObjeto Definicion;
    public int Cantidad;
    public bool Vacio => Definicion == null || Cantidad == 0;
}

public class Inventario
{
    public readonly Espacio[] Espacios;
    public event Action OnCambio;

    public Inventario(int tamanio = 12)
    {
        Espacios = new Espacio[tamanio];
        for (int i = 0; i < tamanio; i++) Espacios[i] = new Espacio();
    }

    /// Devuelve lo que no entró.
    public int Agregar(DefinicionObjeto def, int cantidad)
    {
        // 1. Completar pilas existentes
        foreach (var e in Espacios)
        {
            if (cantidad == 0) break;
            if (e.Definicion != def || e.Cantidad >= def.maxPila) continue;
            int entra = Math.Min(cantidad, def.maxPila - e.Cantidad);
            e.Cantidad += entra;
            cantidad -= entra;
        }
        // 2. Usar espacios vacíos
        foreach (var e in Espacios)
        {
            if (cantidad == 0) break;
            if (!e.Vacio) continue;
            int entra = Math.Min(cantidad, def.maxPila);
            e.Definicion = def;
            e.Cantidad = entra;
            cantidad -= entra;
        }
        OnCambio?.Invoke();
        return cantidad;
    }

    /// Devuelve true solo si había suficiente; si no, no quita nada.
    public bool Quitar(DefinicionObjeto def, int cantidad)
    {
        int total = 0;
        foreach (var e in Espacios) if (e.Definicion == def) total += e.Cantidad;
        if (total < cantidad) return false;

        for (int i = Espacios.Length - 1; i >= 0 && cantidad > 0; i--)
        {
            var e = Espacios[i];
            if (e.Definicion != def) continue;
            int saca = Math.Min(cantidad, e.Cantidad);
            e.Cantidad -= saca;
            cantidad -= saca;
            if (e.Cantidad == 0) e.Definicion = null;
        }
        OnCambio?.Invoke();
        return true;
    }
}
// La vista (MonoBehaviour) se suscribe a OnCambio y dibuja los 12 casilleros; nunca modifica los datos directamente
```

</details>

## Cómo se llega

1. Escribí el modelo sin Unity y probalo con casos
2. Implementá agregar: completar pilas, después espacios vacíos
3. Implementá quitar verificando primero el total
4. Conectá la vista al evento de cambio

## Errores frecuentes

* Lógica del inventario dentro de la UI
* Quitar parcialmente cuando no alcanza
* No devolver el sobrante

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Modelo sin MonoBehaviour | 3 |
| Apilables y no apilables | 2 |
| Lleno y desborde con sobrante | 2 |
| Quitar más de lo que hay | 1 |
| Vista separada que escucha cambios | 2 |
