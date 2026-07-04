# Aula 4 — Gradient Descent: o motor de todo o deep learning

Na aula passada, força bruta encontrou `w` e `b` — mas vimos que isso não escala.
Gradient descent é o algoritmo que treina desde a regressão linear até o ChatGPT.
**Esta é a aula mais importante do curso.**

## A intuição: descendo a montanha no nevoeiro

Imagine a loss como uma **paisagem**: para cada combinação `(w, b)` existe uma
altitude (a loss). Queremos chegar ao **ponto mais baixo do vale** (loss mínima).

Você está nessa montanha, de noite, no nevoeiro — não vê o vale, só sente **a
inclinação do chão sob os pés**. Estratégia óbvia:

1. Sinta para que lado o chão desce;
2. Dê um passo nessa direção;
3. Repita até o chão ficar plano.

Isso é gradient descent. Literalmente: "descida pelo gradiente".

## O que é o gradiente?

O **gradiente** é a "inclinação do chão": ele diz, para cada parâmetro,
**se a loss sobe ou desce quando você aumenta aquele parâmetro** — e o quanto.

Quem calcula isso é a **derivada** (cálculo). Você NÃO precisa dominar cálculo —
precisa da interpretação:

> derivada da loss em relação a `w` = "se eu aumentar `w` um tiquinho,
> a loss muda quanto?"

- Derivada **positiva** → aumentar `w` piora → devemos **diminuir** `w`;
- Derivada **negativa** → aumentar `w` melhora → devemos **aumentar** `w`;
- Derivada **perto de zero** → chão plano → chegamos (num) fundo do vale.

Por isso a regra de atualização anda **contra** o gradiente:

```python
w = w - learning_rate * gradiente_w
b = b - learning_rate * gradiente_b
```

## Para a regressão linear, o gradiente tem fórmula fechada

Com `previsão = w*x + b` e loss MSE, dá para provar (não vamos provar) que:

```python
erro = previsao - y                     # vetor de erros
gradiente_w = 2 * (erro * x).mean()     # derivada da loss em relação a w
gradiente_b = 2 * erro.mean()           # derivada da loss em relação a b
```

Repare como faz sentido: se o modelo está chutando alto (`erro > 0`) em casas
grandes (`x` grande), `gradiente_w` fica bem positivo → `w` diminui. 

## Learning rate — o tamanho do passo

O `learning_rate` (lr, taxa de aprendizado) controla o tamanho do passo:

- **Muito pequeno** (ex.: 0.0000001): funciona, mas leva uma eternidade;
- **Muito grande** (ex.: 1.0): você **pula por cima do vale** e a loss explode
  (diverge — vai para infinito/NaN);
- **Certo**: a loss cai rápido e estabiliza.

É o **hyperparameter** mais importante que existe. *Hyperparameter* = configuração
que VOCÊ escolhe antes do treino (lr, epochs, tamanho da rede), em oposição aos
*parameters* (`w`, `b`) que o treino ajusta sozinho.

## O training loop

Todo treino de ML do mundo tem essa cara:

```python
for epoch in range(n_epochs):            # epoch = uma passada pelos dados
    previsao = w * x + b                 # 1. forward: prever
    loss = mse(previsao, y)              # 2. medir o erro
    grad_w, grad_b = calcular_gradientes()   # 3. backward: para onde ajustar?
    w = w - lr * grad_w                  # 4. dar o passo
    b = b - lr * grad_b
```

Grave esses 4 passos: **forward → loss → backward → update**.
No PyTorch (Módulo 3) cada linha dessas vira uma chamada de biblioteca,
mas a estrutura é idêntica.

## Pratique

```bash
python3 4_gradient_descent.py
```

O script treina a regressão da aula 3 com gradient descent e mostra a loss caindo
epoch a epoch. Depois, experimente os learning rates sugeridos no desafio para
ver a divergência com os próprios olhos.
