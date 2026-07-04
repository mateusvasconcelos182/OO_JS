# Aula 5 — numpy: a fundação de todo o ML

## Por que numpy existe?

Machine learning é, no fundo, **matemática com listas gigantes de números**:
multiplicar matrizes, somar vetores, calcular médias de milhões de valores.

Fazer isso com listas Python e `for` é **lento demais** (Python é interpretado).
O numpy resolve isso: os dados ficam em memória contígua e as operações rodam
em C otimizado. A diferença é de 10× a 100×.

Isso tem nome: **vetorização** — em vez de você escrever o loop, a biblioteca
aplica a operação no array inteiro de uma vez.

```python
import numpy as np    # "np" é o apelido universal — todo mundo usa

# Lista Python: loop manual
resultado = [x * 2 for x in lista]

# numpy: vetorizado — sem loop, roda em C
resultado = array * 2
```

**Este é O conceito da aula.** GPU (Módulo 4) é a mesma ideia levada ao extremo:
em vez de C na CPU, milhares de núcleos fazendo a operação em paralelo.

## Criando arrays

```python
a = np.array([1, 2, 3])              # a partir de lista
matriz = np.array([[1, 2], [3, 4]])  # 2D: lista de listas

np.zeros((3, 4))       # matriz 3x4 de zeros
np.ones(5)             # vetor de uns
np.random.rand(2, 3)   # aleatórios entre 0 e 1 (pesos de rede começam assim!)
np.arange(0, 10, 2)    # como range(): [0 2 4 6 8]
np.linspace(0, 1, 5)   # 5 pontos igualmente espaçados entre 0 e 1
```

## shape — o conceito mais importante

Todo array tem um `shape`: uma tuple com o tamanho de cada dimensão.

```python
vetor = np.array([1, 2, 3])              # shape (3,)      — 1 dimensão
matriz = np.zeros((2, 3))                # shape (2, 3)    — 2 linhas, 3 colunas
imagens = np.zeros((60000, 28, 28))      # shape (60000, 28, 28)
#          ↑ 60 mil imagens de 28×28 pixels — é assim que datasets são guardados
```

**80% dos bugs de iniciante em ML são de shape incompatível.** Quando algo der
errado, a primeira pergunta é sempre: `print(x.shape)`.

## Operações vetorizadas

```python
a = np.array([1, 2, 3])
b = np.array([10, 20, 30])

a + b        # [11 22 33]  — elemento a elemento
a * b        # [10 40 90]
a * 2        # [2 4 6]     — escalar aplicado a todos (broadcasting)
a ** 2       # [1 4 9]

a.sum()      # 6
a.mean()     # 2.0
a.max()      # 3
```

## Multiplicação de matrizes: `@`

A operação central de uma rede neural (você vai ver no Módulo 3):

```python
X = np.random.rand(4, 3)   # 4 amostras, 3 features
W = np.random.rand(3, 2)   # matriz de pesos

saida = X @ W              # shape (4, 2)
```

Regra do shape: `(4, 3) @ (3, 2) → (4, 2)` — o **meio precisa bater**
(3 == 3), e o resultado pega as pontas. Se não bater, erro na hora.

## Broadcasting

O numpy "estica" automaticamente shapes compatíveis:

```python
matriz = np.ones((3, 4))    # shape (3, 4)
linha = np.array([1, 2, 3, 4])   # shape (4,)

matriz + linha    # a linha é somada em CADA linha da matriz
```

É assim que se adiciona o *bias* em todas as amostras de uma vez numa rede neural.

## Indexação e máscaras

```python
dados = np.array([15, 30, 8, 42, 23])

dados[dados > 20]     # [30 42 23] — filtra com condição! ("boolean mask")
matriz[0, :]          # linha 0 inteira
matriz[:, 1]          # coluna 1 inteira
imagens[:1000]        # primeiras 1000 imagens — slicing igual lista
```

## Pratique

```bash
pip install numpy       # se ainda não instalou
python3 5_numpy_basico.py
```

O script inclui uma **corrida: loop Python vs numpy** — rode e veja a diferença.
