# Resolución — Ejercicio 2: Automatización

[Ver consigna](../../../consignas/pr20/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Guía:** usar las acciones de GameCI (`game-ci/unity-test-runner` y `game-ci/unity-builder`) en un workflow de GitHub Actions; la licencia de Unity se configura como *secret* según la documentación de GameCI. Guardar el build como *artifact* del workflow.

**Alternativa local:** un script que llame a Unity en modo batch (`-batchmode -quit -executeMethod Build.Ejecutar`) y a los tests (`-runTests`).

### Respuesta de referencia

<details>
<summary>Respuesta completa: workflow (abrir después de intentarlo)</summary>

```yaml
# .github/workflows/build.yml
name: Build y tests

on:
  push:
    branches: [main]

jobs:
  tests-y-build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          lfs: true

      - uses: actions/cache@v4
        with:
          path: Library
          key: Library-${{ hashFiles('Assets/**', 'Packages/**', 'ProjectSettings/**') }}
          restore-keys: Library-

      - uses: game-ci/unity-test-runner@v4
        env:
          UNITY_LICENSE: ${{ secrets.UNITY_LICENSE }}
          UNITY_EMAIL: ${{ secrets.UNITY_EMAIL }}
          UNITY_PASSWORD: ${{ secrets.UNITY_PASSWORD }}
        with:
          testMode: all

      - uses: game-ci/unity-builder@v4
        env:
          UNITY_LICENSE: ${{ secrets.UNITY_LICENSE }}
          UNITY_EMAIL: ${{ secrets.UNITY_EMAIL }}
          UNITY_PASSWORD: ${{ secrets.UNITY_PASSWORD }}
        with:
          targetPlatform: StandaloneWindows64

      - uses: actions/upload-artifact@v4
        with:
          name: build-windows
          path: build
```

</details>

Las versiones de las acciones (`@v4`) y los *secrets* necesarios para la licencia cambian: verificalos en la documentación de GameCI el día que lo configures.

## Cómo se llega

1. Hacé que los tests corran localmente
2. Configurá la licencia como secret
3. Agregá el workflow de tests y después el de build
4. Verificá con un push

## Errores frecuentes

* Licencia escrita en el workflow
* No cachear `Library` (cada build tarda mucho)
* Workflow que nunca se probó

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Workflow que se dispara con push | 2 |
| Tests corriendo en CI | 3 |
| Build generado y guardado | 3 |
| Licencia como secret (o script local equivalente) | 2 |
