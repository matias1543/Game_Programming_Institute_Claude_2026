# Resolución — Ejercicio 3: Proyecto de Unity en Git

[Ver consigna](../../../consignas/pr04/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Verificación:**
```bash
git status            # no debe listar Library/, Temp/, Logs/, UserSettings/
git lfs ls-files      # debe listar .png, .wav, etc.
```
**Error típico:** activar LFS **después** de haber commiteado binarios (quedan en el historial normal). Solución: `git lfs migrate import` (reescribe el historial; coordinarlo con el equipo).

### Respuesta de referencia

**Comandos de referencia:**
```bash
git init
# .gitignore oficial de Unity: github.com/github/gitignore (archivo Unity.gitignore)
git lfs install
git lfs track "*.png" "*.psd" "*.wav" "*.ogg" "*.fbx" "*.mp4"
git add .gitattributes .gitignore
git add .
git commit -m "Proyecto de Unity con .gitignore y LFS"
git status          # no tiene que listar Library/, Temp/, Logs/, UserSettings/
git lfs ls-files    # tiene que listar los .png y .wav del proyecto
```

## Cómo se llega

1. Creá el proyecto y el repositorio
2. Copiá el `.gitignore` oficial de Unity
3. Configurá LFS **antes** del primer commit con binarios
4. Verificá con `git status` y `git lfs ls-files`

## Errores frecuentes

* Activar LFS después de commitear imágenes
* Olvidar commitear `.gitattributes`
* Subir `Library/`

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| .gitignore oficial | 3 |
| LFS configurado antes de commitear binarios | 4 |
| Verificación con los dos comandos | 3 |
