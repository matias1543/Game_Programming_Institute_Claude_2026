# Resolución — Ejercicio 2: Automatización

[Ver consigna](../../../consignas/pr20/ej2.md)

**Guía:** usar las acciones de GameCI (`game-ci/unity-test-runner` y `game-ci/unity-builder`) en un workflow de GitHub Actions; la licencia de Unity se configura como *secret* según la documentación de GameCI. Guardar el build como *artifact* del workflow.

**Alternativa local:** un script que llame a Unity en modo batch (`-batchmode -quit -executeMethod Build.Ejecutar`) y a los tests (`-runTests`).
