# Aula 3 — Camadas e o forward pass

## De neurônio para camada

Uma **camada (layer)** é um grupo de neurônios que recebem **as mesmas entradas**,
cada um com seus próprios pesos. E aqui entra a mágica do numpy:

**Uma camada inteira é UMA multiplicação de matrizes.**

```python
# 1 neurônio, 3 entradas:       z = w · x + b          (produto escalar)
# 4 neurônios, 3 entradas:      Z = X @ W + b          (matriz!)

X: (n_amostras, 3)     # cada linha = uma amostra
W: (3, 4)              # coluna j = os pesos do neurônio j
b: (4,)                # um bias por neurônio (somado via broadcasting)
Z = X @ W + b          # shape (n_amostras, 4)
```

Todas as amostras × todos os neurônios, de uma vez, sem nenhum loop.
**É exatamente esta operação (matmul) que a GPU acelera** — guarde isso para o
Módulo 4.

## Arquitetura: input → hidden → output

```
   entrada          hidden layer         saída
  x1 ─────┐      ┌── h1 (ReLU) ──┐
          ├──────┤                ├────── y (sigmoid)
  x2 ─────┘      └── h2 (ReLU) ──┘

        W1 (2x2), b1          W2 (2x1), b2
```

- **Input layer**: não é uma camada de verdade, são só os dados;
- **Hidden layers** (camadas escondidas): onde a rede "pensa" — quanto mais
  camadas, mais **deep** ("deep learning" = muitas hidden layers);
- **Output layer**: o formato depende do problema (aula 2: sigmoid, softmax ou nada).

## O forward pass

**Forward pass** (ou *forward propagation*) = passar os dados da entrada até a
saída. Para a rede acima:

```python
def forward(X):
    Z1 = X @ W1 + b1        # camada 1: parte linear
    H  = relu(Z1)           # camada 1: activation
    Z2 = H @ W2 + b2        # camada 2: parte linear
    y  = sigmoid(Z2)        # camada 2: activation (saída binária)
    return y
```

Só isso. Inferência = um forward pass. Quando você "pergunta" algo a um modelo
já treinado, é isso que roda lá dentro.

## De onde vêm os pesos iniciais?

Aleatórios, pequenos e **não todos iguais**:

```python
W1 = np.random.randn(2, 2) * 0.5
```

Se todos os neurônios começassem com pesos iguais, receberiam gradientes iguais
e aprenderiam **a mesma coisa** para sempre (o problema da simetria). O aleatório
quebra o empate e cada neurônio se especializa numa coisa diferente.

## Contando parâmetros

Camada de `n_in` entradas para `n_out` neurônios: `n_in * n_out + n_out` parâmetros.

Rede da aula: `(2*2 + 2) + (2*1 + 1) = 9` parâmetros.
GPT-4: na casa dos **trilhões**. A conta de treinar isso é a razão de existirem
GPUs de dezenas de milhares de dólares — e do Módulo 4 deste curso.

## Pratique

```bash
python3 3_forward_pass.py
```

O script monta essa rede 2→2→1 em numpy puro, roda o forward pass no XOR e mostra
que, **com pesos certos**, a rede resolve o problema impossível da aula 1.
(Os pesos vêm "de fábrica" no script — na próxima aula a rede vai APRENDÊ-los.)
