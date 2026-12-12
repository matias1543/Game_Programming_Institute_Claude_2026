# Resolución — Ejercicio 1: Repositorio del nivel 1

[Ver consigna](../../../consignas/pr04/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Criterios:** `.gitignore` adecuado (si el proyecto es de consola: `bin/`, `obj/`), README con cómo compilar y ejecutar, commits que se pueden leer como un diario del proyecto.

### Respuesta de referencia

**Ejemplo de historial de 10 commits (se lee como un diario):**
```
a1b2c3d Crear proyecto de consola y README
b2c3d4e Agregar .gitignore para bin/ y obj/
c3d4e5f Pedir nombre y clase del jugador
d4e5f6a Validar la clase ingresada
e5f6a7b Agregar clase Personaje con vida encapsulada
f6a7b8c Implementar turno del jugador (atacar, defender, curar)
a7b8c9d Implementar turno del monstruo al azar
b8c9d0e Mostrar estado y resultado final
c9d0e1f Corregir: la defensa duraba más de un turno
d0e1f2a Documentar cómo compilar y ejecutar en el README
```
**README mínimo:** qué es, cómo compilar (`dotnet build`), cómo ejecutar (`dotnet run`), controles y decisiones principales.

## Cómo se llega

1. Creá el repositorio antes de escribir código
2. Agregá `.gitignore` en el primer commit
3. Hacé un commit por cada cambio que se pueda describir en una línea
4. Escribí el README al final con cómo compilar y ejecutar

## Errores frecuentes

* Un solo commit con todo
* Subir `bin/` y `obj/`
* Mensajes como "cambios" o "fix"

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| .gitignore adecuado | 2 |
| README con compilación y ejecución | 3 |
| 10 commits pequeños con mensajes claros | 4 |
| Subido a GitHub | 1 |
