"""PR03 y PR11 — Referencia en Python para verificar BFS y A* sobre las grillas de los ejercicios.
Uso: python grillas.py"""
import heapq
from collections import deque

GRILLA_PR03 = [
    "S...#.....",
    ".##.#.###.",
    ".#..#...#.",
    ".#.###.#..",
    ".#.....#.#",
    ".####.##..",
    "......#...",
    ".####.#.##",
    "......#..G",
    "####......",
]

# Grilla con costos para A*: '.' = 1, '~' = 5 (pantano), '#' = pared
GRILLA_PR11 = [
    "..........",
    "..........",
    "S..~~~~..G",
    "...~~~~...",
    "...~~~~...",
    "...####...",
    "..........",
]
COSTO = {".": 1, "S": 1, "G": 1, "~": 5}


def buscar(grilla, letra):
    for y, fila in enumerate(grilla):
        if letra in fila:
            return (fila.index(letra), y)


def vecinos(grilla, p):
    x, y = p
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nx, ny = x + dx, y + dy
        if 0 <= ny < len(grilla) and 0 <= nx < len(grilla[0]) and grilla[ny][nx] != "#":
            yield (nx, ny)


def reconstruir(vino_de, fin):
    camino = [fin]
    while vino_de[camino[-1]] is not None:
        camino.append(vino_de[camino[-1]])
    return camino[::-1]


def bfs(grilla):
    ini, fin = buscar(grilla, "S"), buscar(grilla, "G")
    cola, vino_de, visitados = deque([ini]), {ini: None}, 0
    while cola:
        actual = cola.popleft(); visitados += 1
        if actual == fin:
            return reconstruir(vino_de, fin), visitados
        for v in vecinos(grilla, actual):
            if v not in vino_de:
                vino_de[v] = actual; cola.append(v)
    return None, visitados


def a_estrella(grilla, usar_heuristica=True):
    ini, fin = buscar(grilla, "S"), buscar(grilla, "G")
    h = (lambda p: abs(p[0] - fin[0]) + abs(p[1] - fin[1])) if usar_heuristica else (lambda p: 0)
    abiertos = [(h(ini), 0, ini)]
    g, vino_de, expandidos, cerrados = {ini: 0}, {ini: None}, 0, set()
    while abiertos:
        _, _, actual = heapq.heappop(abiertos)
        if actual in cerrados:
            continue
        cerrados.add(actual); expandidos += 1
        if actual == fin:
            return reconstruir(vino_de, fin), g[fin], expandidos
        for v in vecinos(grilla, actual):
            ng = g[actual] + COSTO[grilla[v[1]][v[0]]]
            if v not in g or ng < g[v]:
                g[v] = ng; vino_de[v] = actual
                heapq.heappush(abiertos, (ng + h(v), ng, v))
    return None, None, expandidos


def dibujar(grilla, camino):
    filas = [list(f) for f in grilla]
    for x, y in camino[1:-1]:
        filas[y][x] = "*"
    return "\n".join("".join(f) for f in filas)


if __name__ == "__main__":
    camino, visitados = bfs(GRILLA_PR03)
    print(f"PR03 BFS: {len(camino) - 1} pasos, {visitados} celdas visitadas")
    print(dibujar(GRILLA_PR03, camino))
    for usar in (False, True):
        camino, costo, exp = a_estrella(GRILLA_PR11, usar)
        nombre = "A* (Manhattan)" if usar else "Dijkstra (sin heurística)"
        print(f"\nPR11 {nombre}: costo = {costo}, {len(camino) - 1} pasos, {exp} nodos expandidos")
    print(dibujar(GRILLA_PR11, camino))
    camino_bfs, _ = bfs(GRILLA_PR11)
    costo_bfs = sum(COSTO[GRILLA_PR11[y][x]] for x, y in camino_bfs[1:])
    print(f"\nPR11 con BFS (ignora costos): {len(camino_bfs) - 1} pasos pero costo {costo_bfs}")
