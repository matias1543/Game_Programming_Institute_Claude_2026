# Resolución — Ejercicio 3: Proyecto de Unity en Git

[Ver consigna](../../../consignas/pr04/ej3.md)

**Verificación:**
```bash
git status            # no debe listar Library/, Temp/, Logs/, UserSettings/
git lfs ls-files      # debe listar .png, .wav, etc.
```
**Error típico:** activar LFS **después** de haber commiteado binarios (quedan en el historial normal). Solución: `git lfs migrate import` (reescribe el historial; coordinarlo con el equipo).
