# Resolución — Ejercicio 1: Depuración sistemática

[Ver consigna](../../../consignas/pr16/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Criterios:** el bug se reproduce con pasos exactos; el aislamiento reduce el caso; la hipótesis se comprueba antes de cambiar código; la verificación incluye un test o un caso de prueba documentado.

### Respuesta de referencia

**Ejemplo completo (con la [plantilla de reporte de bug](../../../../plantillas/reporte-bug.md)):**

1. **Reproducir:** "Cargar la partida de la ranura 2 después de haber recogido la llave: la puerta sigue cerrada". Pasos exactos: nueva partida → recoger la llave → guardar en ranura 2 → salir al menú → cargar ranura 2 → ir a la puerta. Se reproduce 5 de 5 veces
2. **Aislar:** con una partida nueva sin cargar, la puerta abre. Con una partida cargada pero sin llave, el inventario está bien. El problema está entre **cargar** y **la puerta**
3. **Hipótesis:** "La puerta consulta el inventario en `Start`, antes de que el sistema de guardado cargue los datos". Comprobación: un `Debug.Log` en los dos `Start` muestra que la puerta corre primero
4. **Corrección:** la puerta se suscribe a `Inventario.OnCambio` y vuelve a consultar al cambiar, en lugar de consultar una sola vez
5. **Verificación:** un test de Play Mode que carga una partida con llave y comprueba que la puerta quede habilitada; más los pasos manuales del punto 1

## Cómo se llega

1. Escribí los pasos exactos para reproducir
2. Achicá el caso quitando lo que no influye
3. Escribí la hipótesis y comprobala
4. Corregí y verificá con un test

## Errores frecuentes

* Cambiar código al azar hasta que funcione
* No poder reproducir y "corregir" igual
* No verificar

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Reproducción con pasos exactos | 2 |
| Aislamiento | 2 |
| Hipótesis comprobada antes de cambiar código | 2 |
| Corrección | 2 |
| Verificación con test o caso documentado | 2 |
