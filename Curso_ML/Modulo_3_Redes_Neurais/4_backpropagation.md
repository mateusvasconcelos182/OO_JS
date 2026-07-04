# Aula 4 — Backpropagation: como a rede aprende

Na aula 3, os pesos do XOR vieram prontos. Agora a rede vai **descobri-los
sozinha**. O que falta é só uma coisa: calcular os gradientes de uma rede com
várias camadas. O algoritmo que faz isso é o **backpropagation** (1986) — a
descoberta que descongelou a área inteira.

## O treino continua sendo o mesmo de sempre

```
forward → loss → backward → update
```

Os passos 1, 2 e 4 você já sabe do Módulo 2. O backpropagation é **só o passo 3**:
como calcular `∂loss/∂peso` para um peso **enterrado camadas adentro**?

## A ideia: a regra da cadeia (chain rule)

Pense na rede como uma linha de produção:

```
peso W1 → afeta H → que afeta a saída → que afeta a LOSS
```

Quero saber: "se eu mexer em `W1`, a loss muda quanto?" A resposta é uma
multiplicação de efeitos em cascata:

```
efeito de W1 na loss = (efeito de W1 em H) × (efeito de H na saída) × (efeito da saída na loss)
```

Analogia: se farinha 10% mais cara encarece o pão em 5%, e pão 5% mais caro
derruba as vendas em 2%... o efeito da farinha nas vendas é a multiplicação dos
efeitos ao longo da cadeia.

Isso é a **chain rule** do cálculo. O backpropagation é aplicá-la com organização:

1. **Forward**: calcula a saída, **guardando os valores intermediários** de cada
   camada (vamos precisar deles);
2. **Backward**: começa do erro na saída e vai voltando camada por camada
   (por isso "back"-propagation), multiplicando o erro pelos efeitos locais e
   **distribuindo a culpa** de cada peso no erro final.

"Culpa" é uma ótima intuição: neurônio que contribuiu muito para o erro recebe
gradiente grande → ajuste grande. Quem não influenciou, gradiente ~0 → fica quieto.

## O backward da nossa rede, em código

Para a rede `X → [W1, ReLU] → H → [W2, sigmoid] → p` com loss cross-entropy
(a matemática já mastigada — cada linha é um elo da cadeia):

```python
# na SAÍDA (mesma forma linda do Módulo 2!):
dZ2 = p - y                          # erro na saída

# gradientes da camada 2:
dW2 = H.T @ dZ2 / n                  # culpa dos pesos W2
db2 = dZ2.mean(axis=0)

# propagando o erro PARA TRÁS, através de W2 e da ReLU:
dH  = dZ2 @ W2.T                     # quanto do erro chega em H
dZ1 = dH * (Z1 > 0)                  # gradiente da ReLU: passa onde z>0, zera onde z<0

# gradientes da camada 1:
dW1 = X.T @ dZ1 / n
db1 = dZ1.mean(axis=0)
```

Repare no padrão: **erro da camada → gradientes dos pesos da camada → erro
propagado para a camada anterior → repete**. Com 2 camadas ou 200, é o mesmo loop.

## A honestidade necessária

Estas fórmulas você **não precisa decorar** — o PyTorch (próxima aula) calcula
todas automaticamente (*autograd*). Implementamos uma vez na vida para que o
`loss.backward()` do PyTorch nunca seja uma caixa-preta mágica para você.
É o rito de passagem.

## Pratique

```bash
python3 4_backpropagation.py
```

O script treina a rede 2→2→1 no XOR **do zero, com pesos aleatórios**, e você
assiste a loss cair até a rede resolver o problema sozinha.
