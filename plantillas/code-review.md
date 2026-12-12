# Code review

> **Modo Code Review** del departamento. Se revisa en este orden: **corrección**, **adecuación al contexto**, **legibilidad**, **arquitectura**, **rendimiento**, **mantenibilidad**. Un prototipo y un sistema de producción no se revisan igual: indicá cuál es.

**PR / entrega:** · **Autor:** · **Revisor:** · **Contexto:** prototipo / producción

## 1. Corrección
* ¿Hace lo que dice? ¿Probé los casos límite?
* ¿Hay errores posibles (null, índices, división por cero, orden de ejecución)?

## 2. Adecuación al contexto
* ¿La complejidad es proporcional al problema? (☐ sobreingeniería · ☐ falta estructura · ☐ adecuado)
* ¿Cada patrón usado resuelve un problema concreto?

## 3. Legibilidad
* Nombres claros · funciones cortas · comentarios que explican el **por qué**

## 4. Arquitectura
* Responsabilidades separadas · acoplamiento bajo · datos de diseño fuera del código · eventos desuscriptos

## 5. Rendimiento (si es código que corre seguido)
* ☐ Sin búsquedas en `Update` · ☐ Sin basura por frame · ☐ Complejidad razonable · ☐ Medido si hay dudas

## 6. Mantenibilidad
* ¿Otra persona podría cambiarlo en 6 meses? ¿Hay tests donde corresponde?

## Comentarios
| Archivo / línea | Tipo (bloqueante / sugerencia / pregunta / elogio) | Comentario |
|---|---|---|

## Decisión
☐ Aprobar · ☐ Aprobar con cambios menores · ☐ Pedir cambios

*Revisá el código, no a la persona. Explicá el porqué de cada pedido.*
