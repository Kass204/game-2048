import numpy as np
import random
import os

def limpar():
    os.system('cls' if os.name == 'nt' else 'clear')


matriz = np.array([
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
])
def random_number():
    return random.choices([2, 4], weights=[70, 30], k=1)[0]

def insert_in_random_position(matriz, i):
    for _ in range(i):
        empty_positions = [(i, j) for i in range(4) for j in range(4) if matriz[i][j] == 0]
        if empty_positions:
            i, j = random.choice(empty_positions)
            matriz[i][j] = random_number()

def print_matriz(matriz):
    for linha in matriz:
        for valor in linha:
            print(valor, end="  ")
        print()

def matriz_moviment(matriz, direction):
    n = len(matriz)

    def move_linha(linha):
        linha = [x for x in linha if x != 0]
        nova = []
        i = 0
        while i < len(linha):
            if i + 1 < len(linha) and linha[i] == linha[i + 1]:
                nova.append(linha[i] * 2)
                i += 2
            else:
                nova.append(linha[i])
                i += 1
        return nova + [0] * (n - len(nova))

    if direction == 'a':
        for i in range(n):
            matriz[i] = move_linha(matriz[i])

    elif direction == 'd':
        for i in range(n):
            matriz[i] = move_linha(matriz[i][::-1])[::-1]

    elif direction == 'w':
        colunas = list(zip(*matriz))
        novas = []
        for col in colunas:
            novas.append(move_linha(list(col)))
        matriz[:] = [list(l) for l in zip(*novas)]

    elif direction == 's':
        colunas = list(zip(*matriz))
        novas = []
        for col in colunas:
            novas.append(move_linha(list(col)[::-1])[::-1])
        matriz[:] = [list(l) for l in zip(*novas)]

    return matriz




insert_in_random_position(matriz, 2)
while True:
    
    print_matriz(matriz)
    moviment = str(input("Pression W/A/S/D para mover: ")).lower()
    matriz = matriz_moviment(matriz, moviment)
    insert_in_random_position(matriz, 1)
    limpar()