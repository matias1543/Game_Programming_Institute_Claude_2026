# Resolución — Ejercicio 2: Producto punto y cruz

[Ver consigna](../../../consignas/pr05/ej2.md)

Valores verificados con [`verificacion.py`](../verificacion.py):

| Objetivo | Producto punto | Ángulo | ¿Delante? | ¿En el cono de 90°? | Lado |
|---|---|---|---|---|---|
| (3, 0, 4) | 0,800 | 36,87° | Sí | **Sí** | Derecha |
| (4, 0, −3) | −0,600 | 126,87° | No (detrás) | No | Derecha |
| (−5, 0, 5) | 0,707 | 45,00° | Sí | **No** (justo en el borde: el ángulo no es menor que 45°) | Izquierda |

* **Cono**: comparar el producto punto con cos(45°) ≈ 0,707
* **Lado**: en Unity, `Vector3.Cross(forward, direccion).y > 0` → derecha; `< 0` → izquierda
* **Caso borde**: decidí si el borde cuenta (`>` o `>=`) y documentalo; los errores de punto flotante hacen que justo en el borde el resultado sea impredecible
