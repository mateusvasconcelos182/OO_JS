# Aula 1 — O neurônio artificial

## Você já conhece o neurônio (surpresa!)

Um **neurônio artificial** é isto:

```
saida = ativacao(w1*x1 + w2*x2 + ... + wn*xn + b)
```

Olhe bem... é a **regressão linear do Módulo 2** (`w*x + b`, agora com várias
entradas) passada por uma função (a **activation function** — a sigmoid da aula
de classificação era uma!).

Você já treinou um neurônio sem saber. Uma rede neural é só **muitos desses
ligados uns nos outros**.

## A inspiração biológica (rapidinho)

O neurônio do cérebro recebe sinais de outros neurônios pelas sinapses; algumas
conexões são fortes, outras fracas; se a soma dos estímulos passa de um limiar,
o neurônio **dispara**.

O neurônio artificial imita a caricatura disso:

- **inputs** `x1..xn` = sinais que chegam;
- **weights** `w1..wn` = força de cada conexão (o que o treino ajusta!);
- **bias** `b` = o quão "fácil" é disparar;
- **activation** = a decisão de disparar ou não.

Não leve a analogia longe demais — redes neurais são matemática, não neurociência.

## O Perceptron (1958!)

O modelo mais antigo: activation = degrau ("disparou ou não"):

```python
def perceptron(x, w, b):
    z = np.dot(w, x) + b          # soma ponderada
    return 1 if z > 0 else 0      # degrau
```

Um perceptron consegue aprender qualquer problema **linearmente separável** —
onde dá para separar as classes com uma linha reta (2D), um plano (3D)...

### Portas lógicas com um neurônio

Escolhendo pesos certos, um neurônio implementa AND e OR:

```python
# AND: só dispara se AMBAS entradas forem 1
w = [1, 1], b = -1.5     # 1+1-1.5 = 0.5 > 0 ✓ | 1+0-1.5 = -0.5 ✗

# OR: dispara se QUALQUER entrada for 1
w = [1, 1], b = -0.5
```

### ...e o XOR que derrubou o campo

XOR (ou exclusivo: 1 se as entradas forem **diferentes**) **não é linearmente
separável** — desenhe os 4 pontos e tente separá-los com UMA reta. Impossível.

Em 1969, provaram que o perceptron jamais aprenderia XOR. O financiamento sumiu
e a área congelou por anos (o primeiro "inverno da IA").

A solução? **Empilhar neurônios em camadas** — redes multicamadas resolvem XOR
com facilidade. Só faltava saber treiná-las... o que só destravou nos anos 80
com o **backpropagation** (aula 4). Nós vamos treinar uma rede no XOR como rito
de passagem. 

## Vetorizando: um neurônio em numpy

```python
x = np.array([0.5, 0.8, 0.2])      # 3 features de entrada
w = np.array([0.4, -0.6, 0.9])     # 3 pesos
b = 0.1

z = np.dot(w, x) + b               # produto escalar: w1*x1 + w2*x2 + w3*x3
saida = 1 / (1 + np.exp(-z))       # activation sigmoid
```

## Pratique

```bash
python3 1_neuronio_e_perceptron.py
```

O script implementa o neurônio, monta AND/OR na mão, e mostra o XOR resistindo.
