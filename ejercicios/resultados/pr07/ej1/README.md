# Resolución — Ejercicio 1: Tipos de cuerpo

[Ver consigna](../../../consignas/pr07/ej1.md)

**Justificación esperada:** caja dinámica (la mueve la física); plataforma cinemática con `MovePosition` en `FixedUpdate` (empuja pero no la empujan); personaje con `CharacterController` (control preciso, escalones); paredes estáticas (sin Rigidbody).

**Error típico:** el personaje no se mueve con la plataforma → hay que sumar el desplazamiento de la plataforma al personaje (o emparentarlo mientras está encima, con cuidado con la escala).
