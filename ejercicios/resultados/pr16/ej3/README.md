# Resolución — Ejercicio 3: Consola de desarrollo

[Ver consigna](../../../consignas/pr16/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Excluir del build de release:**
```csharp
#if DEVELOPMENT_BUILD || UNITY_EDITOR
    // registrar comandos de la consola
#endif
```
O un *assembly definition* de debug con *Define Constraints*. **Verificar** en un build de release que la consola no aparece.

### Respuesta de referencia

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;

public class ConsolaDebug : MonoBehaviour
{
#if DEVELOPMENT_BUILD || UNITY_EDITOR
    private readonly Dictionary<string, Action<string[]>> comandos = new();
    private bool visible, mostrarFps;
    private string entrada = "";
    private string ultimoMensaje = "";
    [SerializeField] private Transform jugador;
    [SerializeField] private Vida vidaJugador;
    [SerializeField] private GameObject prefabEnemigo;

    private void Awake()
    {
        comandos["god"] = _ => { vidaJugador.Invulnerable = !vidaJugador.Invulnerable; ultimoMensaje = $"Invencible: {vidaJugador.Invulnerable}"; };
        comandos["tp"] = a =>
        {
            if (a.Length == 3 && float.TryParse(a[0], out var x) && float.TryParse(a[1], out var y) && float.TryParse(a[2], out var z))
                jugador.position = new Vector3(x, y, z);
            else ultimoMensaje = "Uso: tp x y z";
        };
        comandos["spawn"] = _ => Instantiate(prefabEnemigo, jugador.position + jugador.forward * 3f, Quaternion.identity);
        comandos["fps"] = _ => mostrarFps = !mostrarFps;
    }

    private void Update()
    {
        if (Input.GetKeyDown(KeyCode.BackQuote)) visible = !visible;
    }

    private void OnGUI()
    {
        if (mostrarFps) GUI.Label(new Rect(10, 10, 120, 20), $"{1f / Time.unscaledDeltaTime:F0} fps");
        if (!visible) return;

        GUI.Box(new Rect(10, 40, 400, 60), "");
        GUI.SetNextControlName("consola");
        entrada = GUI.TextField(new Rect(20, 50, 380, 20), entrada);
        GUI.Label(new Rect(20, 75, 380, 20), ultimoMensaje);
        GUI.FocusControl("consola");

        if (Event.current.type == EventType.KeyDown && Event.current.keyCode == KeyCode.Return)
        {
            var partes = entrada.Trim().Split(' ', StringSplitOptions.RemoveEmptyEntries);
            if (partes.Length > 0 && comandos.TryGetValue(partes[0].ToLower(), out var cmd)) cmd(partes[1..]);
            else ultimoMensaje = "Comando desconocido";
            entrada = "";
        }
    }
#endif
}
```

</details>

**Verificación:** hacer un build de release (sin *Development Build*) y comprobar que la tecla no abre nada. Opcional: buscar el texto "Comando desconocido" en los archivos del build: no debería aparecer, porque el código no se compiló.

## Cómo se llega

1. Elegí los 4 comandos más útiles para tu juego
2. Hacé una forma de abrir la consola
3. Envolvé todo con la directiva de compilación
4. Hacé un build de release y verificá

## Errores frecuentes

* Dejar la consola en el build final
* Comandos que rompen el juego sin aviso
* No validar los argumentos

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| 4 comandos útiles | 4 |
| Fuera del build de release | 3 |
| Verificado en un build de release | 2 |
| Uso claro (tecla, mensajes) | 1 |
