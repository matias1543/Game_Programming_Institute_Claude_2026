# Resolución — Ejercicio 3: Inventario

[Ver consigna](../../../consignas/pr10/ej3.md)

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
