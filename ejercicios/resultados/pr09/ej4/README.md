# Resolución — Ejercicio 4: ScriptableObjects

[Ver consigna](../../../consignas/pr09/ej4.md)

**Por qué la vida actual no va en el ScriptableObject:** el asset es **compartido** por todos los enemigos de ese tipo (si uno recibe daño, "todos" lo reciben) y en el editor los cambios en Play Mode **quedan guardados** en el asset. El ScriptableObject guarda la **definición** (vida máxima); el componente guarda el **estado** (vida actual).
