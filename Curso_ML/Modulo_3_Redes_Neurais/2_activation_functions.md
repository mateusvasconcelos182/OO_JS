# Aula 2 — Activation functions: o tempero não-linear

## Por que elas existem? (o motivo é profundo)

Experimento mental: empilhe duas camadas **sem** activation:

```
camada 1: h = W1 @ x + b1
camada 2: y = W2 @ h + b2

substituindo:  y = W2 @ (W1 @ x + b1) + b2
                 = (W2 @ W1) @ x + (W2 @ b1 + b2)
                 =     W' @ x +        b'          ← uma única camada linear!
```

**Sem activation, empilhar 100 camadas = 1 camada.** Toda a profundidade colapsa
numa transformação linear só, e continuamos incapazes de resolver o XOR.

A activation function quebra essa linearidade. É ela que permite à rede aprender
curvas, quinas, fronteiras complexas — qualquer função, na verdade (existe um
teorema sobre isso, o *universal approximation theorem*).

## As 4 que você precisa conhecer

### 1. Sigmoid — a veterana

```python
sigmoid(z) = 1 / (1 + e^(-z))        # saída: (0, 1)
```

Boa como **saída** de classificação binária (é uma probabilidade).
Ruim **dentro** da rede: nas pontas ela fica plana, o gradiente vira ~0 e as
camadas fundas param de aprender (**vanishing gradient**).

### 2. Tanh

```python
tanh(z)                               # saída: (-1, 1)
```

Sigmoid re-centrada em zero. Mesmo problema de saturação nas pontas.

### 3. ReLU — a rainha do deep learning moderno

```python
relu(z) = max(0, z)                   # negativo vira 0, positivo passa direto
```

Absurdamente simples e é a **default em praticamente toda rede moderna**:

- Não satura no lado positivo → gradiente não some;
- Baratíssima de calcular (um `if`);
- Funciona. Empiricamente, muito bem.

Fraqueza: neurônios podem "morrer" (travar no lado 0 e nunca mais ativar).
Variantes como Leaky ReLU e GELU atacam isso — refinamentos, mesma ideia.

### 4. Softmax — a saída de classificação multi-classe

Recebe um vetor de pontuações (**logits**) e devolve **probabilidades que somam 1**:

```python
softmax([2.0, 1.0, 0.1]) = [0.66, 0.24, 0.10]     # soma = 1.0
```

É a última camada do classificador de dígitos (MNIST, aula 6): 10 saídas,
uma probabilidade por dígito. "Soft"max porque é um argmax suavizado — aponta o
maior, mas mantém as dúvidas.

## Receita prática (decore isto)

| Onde | Use |
|------|-----|
| Camadas escondidas (hidden layers) | **ReLU** |
| Saída: classificação binária | **Sigmoid** (1 neurônio) |
| Saída: classificação multi-classe | **Softmax** (1 neurônio por classe) |
| Saída: regressão (prever número) | **Nenhuma** (linear) |

## Pratique

```bash
python3 2_activation_functions.py
```

O script implementa as 4 e mostra numericamente o vanishing gradient da sigmoid
e por que a ReLU escapa dele.
