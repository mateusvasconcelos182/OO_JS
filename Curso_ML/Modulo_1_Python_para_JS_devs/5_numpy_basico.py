# Aula 5 — numpy básico: arrays, shape, vetorização, broadcasting
# Rode com: python3 5_numpy_basico.py
import time

import numpy as np   # "np" é o apelido universal

# ---------- Criando arrays ----------
a = np.array([1, 2, 3])
matriz = np.array([[1, 2, 3],
                   [4, 5, 6]])
print(a)
print(matriz)
print(np.zeros((2, 3)))          # matriz de zeros
print(np.random.rand(2, 2))      # aleatórios [0,1) — pesos de rede nascem assim

# ---------- shape: O conceito mais importante ----------
print(f"shape do vetor:  {a.shape}")        # (3,)
print(f"shape da matriz: {matriz.shape}")   # (2, 3) = 2 linhas, 3 colunas

# um dataset de imagens é só um array 3D:
imagens_fake = np.zeros((1000, 28, 28))     # 1000 imagens de 28x28 pixels
print(f"dataset: {imagens_fake.shape}")

# ---------- Operações vetorizadas (SEM loop!) ----------
b = np.array([10, 20, 30])
print(a + b)      # [11 22 33]
print(a * b)      # [10 40 90]
print(a * 2)      # [2 4 6]
print(a ** 2)     # [1 4 9]
print(f"soma={b.sum()}, média={b.mean()}, máx={b.max()}")

# ---------- Multiplicação de matrizes: @ ----------
# A operação central de uma rede neural (Módulo 3)!
X = np.random.rand(4, 3)    # 4 amostras, 3 features cada
W = np.random.rand(3, 2)    # pesos: 3 entradas -> 2 saídas
saida = X @ W
print(f"(4,3) @ (3,2) = {saida.shape}")   # (4, 2) — o meio precisa bater

# ---------- Broadcasting ----------
matriz_uns = np.ones((3, 4))
linha = np.array([1, 2, 3, 4])
print(matriz_uns + linha)   # a linha foi somada em CADA linha da matriz
# é assim que o "bias" é somado em todas as amostras de uma vez

# ---------- Máscaras booleanas ----------
dados = np.array([15, 30, 8, 42, 23])
print(dados > 20)            # [False  True False  True  True]
print(dados[dados > 20])     # [30 42 23] — filtro direto!

# ---------- A corrida: loop Python vs numpy vetorizado ----------
N = 5_000_000
lista = list(range(N))
array = np.arange(N)

inicio = time.perf_counter()
soma_lenta = 0
for x in lista:              # jeito "JavaScript": loop manual
    soma_lenta += x * 2
tempo_loop = time.perf_counter() - inicio

inicio = time.perf_counter()
soma_rapida = (array * 2).sum()    # jeito numpy: vetorizado, roda em C
tempo_numpy = time.perf_counter() - inicio

print(f"\nloop Python: {tempo_loop:.3f}s")
print(f"numpy:       {tempo_numpy:.3f}s")
print(f"numpy foi {tempo_loop / tempo_numpy:.0f}x mais rápido!")
# Guarde essa ideia: a GPU (Módulo 4) é ISSO levado ao extremo —
# milhares de núcleos aplicando a operação em paralelo.

# ---------- Desafio ----------
# 1. Crie uma matriz 5x5 aleatória e imprima a média de cada coluna.
#    Dica: matriz.mean(axis=0)  (axis=0 = "ao longo das linhas")
# 2. Crie um vetor com 100 números e use uma máscara para contar
#    quantos são maiores que 0.5. Dica: (v > 0.5).sum()
