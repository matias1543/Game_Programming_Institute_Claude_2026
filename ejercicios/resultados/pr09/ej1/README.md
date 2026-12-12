# Resolución — Ejercicio 1: Detectar sobreingeniería

[Ver consigna](../../../consignas/pr09/ej1.md)

1. **Sobreingeniería**: un juego chico no necesita un contenedor de dependencias; referencias en el Inspector alcanzan
2. **Falta estructura**: 40 estados piden State, una FSM jerárquica o un behaviour tree
3. **Justificado**: object pool
4. **Aceptable con cuidado**: un servicio de audio único; vigilar que no se convierta en "todo es singleton"
5. **Sobreingeniería (YAGNI)**: crear la interfaz cuando aparezca la segunda implementación
