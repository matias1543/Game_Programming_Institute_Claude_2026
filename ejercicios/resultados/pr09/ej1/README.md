# Resolución — Ejercicio 1: Detectar sobreingeniería

[Ver consigna](../../../consignas/pr09/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

1. **Sobreingeniería**: un juego chico no necesita un contenedor de dependencias; referencias en el Inspector alcanzan
2. **Falta estructura**: 40 estados piden State, una FSM jerárquica o un behaviour tree
3. **Justificado**: object pool
4. **Aceptable con cuidado**: un servicio de audio único; vigilar que no se convierta en "todo es singleton"
5. **Sobreingeniería (YAGNI)**: crear la interfaz cuando aparezca la segunda implementación

### Respuesta de referencia

La lista de la sección anterior es la respuesta completa. Señal para decidir en cada caso: **¿qué problema concreto, que ya tengo, resuelve este patrón?** Si la respuesta es "por si algún día...", es sobreingeniería; si hay un dolor actual (40 estados, 200 balas por segundo), está justificado.

## Cómo se llega

1. Para cada caso, nombrá el problema real
2. Preguntá si el patrón resuelve ese problema hoy
3. Proponé la alternativa más simple que funcione

## Errores frecuentes

* Clasificar todo como sobreingeniería
* No justificar con el problema
* Confundir "singleton" con "mala práctica" siempre

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| 5 casos clasificados correctamente | 5 |
| Justificación con el problema concreto | 4 |
| Alternativa propuesta cuando no se justifica | 1 |
