# Resolución — Ejercicio 4: Independencia del framerate

[Ver consigna](../../../consignas/pr06/ej4.md)

**Resultado esperado:** sin `deltaTime`, a 144 fps el cubo avanza ≈ 4,8 veces más que a 30 fps en el mismo tiempo; con `deltaTime`, avanzan lo mismo (con pequeñas diferencias por redondeo).

**Nota:** `Application.targetFrameRate` puede ser ignorado si la sincronización vertical (*VSync*) está activa: desactivarla en *Quality* para la prueba.
