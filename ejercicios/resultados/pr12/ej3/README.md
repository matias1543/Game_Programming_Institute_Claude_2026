# Resolución — Ejercicio 3: Versionado

[Ver consigna](../../../consignas/pr12/ej3.md)

**Pseudocódigo de migración:**
```
cargar el texto
leer solo la versión (clase mínima con un campo version)
si version == 1: migrar de 1 a 2 (agregar durabilidad = máxima a cada objeto)
si version == 2: ... (migraciones encadenadas)
deserializar con la clase actual
```
**Criterio:** probar con un archivo **real** guardado por la versión anterior, guardado en el repositorio como caso de prueba.
