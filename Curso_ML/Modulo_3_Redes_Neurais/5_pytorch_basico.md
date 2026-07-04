# Aula 5 — PyTorch: o framework das redes neurais

Você implementou uma rede na unha. Parabéns — agora nunca mais vai precisar. 
**PyTorch** é o framework de deep learning mais usado do mundo (na pesquisa e em
boa parte da indústria; o concorrente é o TensorFlow). É o que rodará na GPU no
Módulo 4 e no SageMaker no Módulo 6.

```bash
pip install torch
```

## Tensor: o numpy array com superpoderes

O objeto central do PyTorch é o **tensor** — para todos os efeitos práticos,
um array numpy que:

1. Pode morar na **GPU** (`tensor.to("cuda")` — Módulo 4);
2. **Lembra das operações** feitas com ele, para calcular gradientes sozinho.

```python
import torch

t = torch.tensor([[1.0, 2.0], [3.0, 4.0]])
t.shape           # torch.Size([2, 2]) — igual numpy
t + 10, t @ t     # mesmas operações vetorizadas
t.numpy()         # conversão de/para numpy é trivial
```

A API é 90% igual à do numpy (`zeros`, `randn`, `mean`, slicing, broadcasting...).
Tudo que você aprendeu se transfere.

## Autograd: o backpropagation automático

A aula passada inteira... em três linhas:

```python
w = torch.tensor(2.0, requires_grad=True)   # "rastreie as operações com w"
loss = (w * 3 - 12) ** 2                    # forward (PyTorch grava o "filme")
loss.backward()                             # backprop AUTOMÁTICO (rebobina o filme)
w.grad                                      # ∂loss/∂w, prontinho: -36.0
```

`requires_grad=True` liga o rastreamento; `loss.backward()` aplica a chain rule
por todo o grafo de operações. Qualquer rede, qualquer profundidade. Você sabe
o que ele está fazendo por dentro — implementou ontem.

## As peças de uma rede em PyTorch

```python
import torch.nn as nn

class MinhaRede(nn.Module):                  # todo modelo herda de nn.Module
    def __init__(self):
        super().__init__()
        self.camada1 = nn.Linear(2, 4)       # W1 (2x4) + b1 — criados e inicializados
        self.camada2 = nn.Linear(4, 1)       # W2 (4x1) + b2    automaticamente

    def forward(self, x):                    # o forward pass — você define o fluxo
        h = torch.relu(self.camada1(x))
        return self.camada2(h)               # devolve logits (sem sigmoid — já explico)
```

- `nn.Linear(entradas, saidas)` = uma camada (`X @ W + b`), com pesos já
  inicializados do jeito certo;
- O `backward` você **não escreve** — o autograd deriva do seu `forward`.

## O training loop canônico

Compare com o seu loop numpy — é um mapeamento 1-para-1:

```python
modelo = MinhaRede()
loss_fn = nn.BCEWithLogitsLoss()             # cross-entropy binária (com sigmoid embutida)
otimizador = torch.optim.Adam(modelo.parameters(), lr=0.01)

for epoch in range(1000):
    logits = modelo(X)                       # 1. forward
    loss = loss_fn(logits, y)                # 2. loss
    otimizador.zero_grad()                   #    (zera gradientes da rodada anterior)
    loss.backward()                          # 3. backward — backprop automático
    otimizador.step()                        # 4. update — dá o passo por você
```

Duas novidades boas:

- **Adam**: um gradient descent turbinado que adapta o learning rate por
  parâmetro. É o otimizador default do mercado (`SGD` é o clássico que você
  implementou);
- **`BCEWithLogitsLoss`**: recebe os **logits** crus (sem sigmoid no forward) e
  aplica sigmoid + cross-entropy de forma numericamente estável. Por isso o
  `forward` termina "seco". Para multi-classe, o equivalente é `CrossEntropyLoss`
  (softmax embutido).

- **`zero_grad()`**: o PyTorch **acumula** gradientes por padrão; esquecê-lo é
  o bug clássico de iniciante (os gradientes de todas as epochs se somam e o
  treino endoidece).

## Pratique

```bash
python3 5_pytorch_basico.py
```

O script refaz o XOR da aula 4 em PyTorch — compare os dois arquivos lado a lado
e veja cada pedaço numpy virar uma linha de framework.
