# Resolución — Ejercicio 3: Consola de desarrollo

[Ver consigna](../../../consignas/pr16/ej3.md)

**Excluir del build de release:**
```csharp
#if DEVELOPMENT_BUILD || UNITY_EDITOR
    // registrar comandos de la consola
#endif
```
O un *assembly definition* de debug con *Define Constraints*. **Verificar** en un build de release que la consola no aparece.
