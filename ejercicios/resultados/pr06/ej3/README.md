# Resolución — Ejercicio 3: Prefabs y spawner

[Ver consigna](../../../consignas/pr06/ej3.md)

**Guía:**
* `[SerializeField] private Moneda prefab;` y `Instantiate(prefab, posicion, Quaternion.identity)`
* Contar las monedas activas (lista o contador que se decrementa con un evento al recogerlas), no buscarlas con `Find`
* Variante: *Create > Prefab Variant* desde el prefab base; cambiar material y valor

**Decisión a justificar:** ¿corrutina, `Awaitable` o temporizador en `Update`? Las tres sirven; elegí la más clara para vos.
