# -------------------------------------------
# LABERINTO CON BACKTRACKING + MEMO (ENERGÍA)
# -------------------------------------------

laberinto = [
    [1, 1, 1, 1, 99, 1, 1, 1, 'I'],
    [1, 99, 99, 1, 99, 1, 99, 1, 99],
    [1, 1, 99, 1, 1, 1, 99, 1, 99],
    [99, 1, 99, 1, 99, 99, 99, 1, 99],
    [1, 1, 99, -1, 1, 1, 1, 3, 99],
    [-2, 99, 99, 1, 99, 99, 99, 1, 1],
    [1, 99, 1, -1, 1, 1, 1, 1, 99],
    [1, 99, 99, 99, 99, 2, 99, 1, 99],
    ['F', 1, 3, 1, 1, 1, 99, 1, 1]
]

INICIO = (0, 8)  # 'I'
FIN = (8, 0)     # 'F'
ENERGIA_INICIAL = 18

# Movimientos priorizando ARRIBA y IZQUIERDA
MOVS = [(-1,0),(0,-1),(1,0),(0,1)]  # arriba, izquierda, abajo, derecha

memo = {}  # Memoización: (fila, col, energia) -> True/False

def dentro(f,c):
    return 0 <= f < 9 and 0 <= c < 9

def costo_celda(valor):
    if valor in ('I','F'):
        return 0
    if valor == 99:
        return None
    return valor

def backtracking(f, c, energia, camino):
    if (f,c) == FIN:
        return True

    # Memoización para evitar repetir estados imposibles
    if (f,c,energia) in memo:
        return False
    memo[(f,c,energia)] = True

    for df, dc in MOVS:
        nf, nc = f + df, c + dc
        if not dentro(nf,nc):
            continue
        valor = laberinto[nf][nc]
        costo = costo_celda(valor)
        if costo is None:
            continue

        # Si la celda es negativa, devuelve energía
        if costo < 0:
            nueva_energia = energia - costo * -1  # ej: -1 devuelve 1
        else:
            nueva_energia = energia - costo

        if nueva_energia < 0:
            continue

        camino.append((nf,nc))
        if backtracking(nf,nc,nueva_energia,camino):
            return True
        camino.pop()

    return False

def imprimir_laberinto(camino):
    matriz = [['-' for _ in range(9)] for _ in range(9)]
    for f in range(9):
        for c in range(9):
            matriz[f][c] = laberinto[f][c]
    for f,c in camino:
        if (f,c) != INICIO and (f,c) != FIN:
            matriz[f][c] = '*'
    matriz[INICIO[0]][INICIO[1]] = 'I'
    matriz[FIN[0]][FIN[1]] = 'F'
    
    print("\n--- LABERINTO CON RUTA ---\n")
    for fila in matriz:
        print(fila)

def resolver():
    print("\n--- LABERINTO ORIGINAL ---\n")
    for fila in laberinto:
        print(fila)

    camino = [INICIO]
    if backtracking(INICIO[0], INICIO[1], ENERGIA_INICIAL, camino):
        print("\nRuta encontrada:", camino)
        imprimir_laberinto(camino)
    else:
        print("No existe un camino posible con la energía disponible.")

if __name__ == "__main__":
    resolver()
