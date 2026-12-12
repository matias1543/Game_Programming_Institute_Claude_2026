# Resolución — Ejercicio 4: Behaviour tree o utility

[Ver consigna](../../../consignas/pr11/ej4.md)

**Criterios:**
* **Behaviour tree**: selector en la raíz (¿muriendo? → retirarse · ¿recibió daño hace poco? → cubrirse · ¿ve al jugador? → secuencia: llamar refuerzos si no lo hizo → atacar · si no → patrullar)
* **Utility**: puntaje de cada acción con curvas (hambre alta → comer muy valioso); elegir la de mayor puntaje con algo de inercia para que no cambie de acción cada frame
* **Justificación**: por qué no alcanza (o sí alcanzaría) una máquina de estados
