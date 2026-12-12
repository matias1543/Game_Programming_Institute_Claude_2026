"""PR05 — Verificación numérica de los ejercicios de matemática.
Uso: python verificacion.py"""
import math


def ej1():
    print("== Ejercicio 1: vectores")
    A, B = (2, 3), (8, 11)
    d = (B[0] - A[0], B[1] - A[1])
    m = math.hypot(*d)
    print(f"B - A = {d}, distancia = {m}, dirección = ({d[0]/m:.2f}, {d[1]/m:.2f})")
    i = (1, 1)
    mi = math.hypot(*i)
    print(f"input (1,1): magnitud = {mi:.4f} → {100*(mi-1):.1f} % más rápido; normalizado = ({1/mi:.4f}, {1/mi:.4f})")
    v, dt = 5, 1 / 60
    print(f"a 5 u/s y 60 fps se mueve {v*dt:.4f} u por frame; a 30 fps {v/30:.4f} u por frame; en 1 s, 5 u en ambos")


def dot(a, b): return sum(x * y for x, y in zip(a, b))
def norm(a):
    m = math.sqrt(dot(a, a)); return tuple(x / m for x in a)
def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def ej2():
    print("\n== Ejercicio 2: producto punto y cruz (forward = (0,0,1))")
    fwd = (0, 0, 1)
    for p in ((3, 0, 4), (4, 0, -3), (-5, 0, 5)):
        d = norm(p); c = dot(fwd, d)
        ang = math.degrees(math.acos(c))
        lado = "derecha" if cross(fwd, d)[1] > 0 else "izquierda"
        print(f"objetivo {p}: dot = {c:.3f}, ángulo = {ang:.2f}°, "
              f"{'delante' if c > 0 else 'detrás'}, a la {lado}, "
              f"¿en cono de 90°? {c > math.cos(math.radians(45))}")


def ej3():
    print("\n== Ejercicio 3: trigonometría")
    print(f"torreta en (0,0) apuntando a (-3,3): Atan2 = {math.degrees(math.atan2(3, -3)):.1f}°")
    n, abanico = 5, 60
    angs = [-abanico/2 + i * abanico/(n-1) for i in range(n)]
    print(f"abanico de {n} balas en {abanico}°: {angs}")
    r, w = 2, 90
    for t in (0, 1, 2):
        a = math.radians(w * t)
        print(f"órbita r={r}, {w}°/s, t={t}s: ({r*math.cos(a):.2f}, {r*math.sin(a):.2f})")


def ej5():
    print("\n== Ejercicio 5: Lerp y framerate (de 0 a 10 durante 1 s)")
    for fps in (30, 60, 144):
        x = 0
        for _ in range(fps):
            x = x + (10 - x) * 0.1
        print(f"Lerp(x, 10, 0.1) por frame a {fps} fps → {x:.3f}")
    k = -60 * math.log(0.9)
    print(f"suavizado exponencial equivalente: k = {k:.3f}")
    for fps in (30, 60, 144):
        x, dt = 0, 1 / fps
        for _ in range(fps):
            x = x + (10 - x) * (1 - math.exp(-k * dt))
        print(f"con 1 - exp(-k·dt) a {fps} fps → {x:.3f}")


if __name__ == "__main__":
    ej1(); ej2(); ej3(); ej5()
