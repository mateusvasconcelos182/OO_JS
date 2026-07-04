# Aula 2 — Activation functions: sigmoid, tanh, ReLU, softmax
# Rode com: python3 2_activation_functions.py
import numpy as np


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def tanh(z):
    return np.tanh(z)


def relu(z):
    return np.maximum(0, z)      # elemento a elemento: max(0, z)


def softmax(z):
    exp = np.exp(z - z.max())    # subtrair o máximo evita overflow numérico
    return exp / exp.sum()


# ---------- Comparando as saídas ----------
z = np.array([-5.0, -1.0, 0.0, 1.0, 5.0])
print("z:      ", z)
print("sigmoid:", sigmoid(z).round(3))   # espremido em (0, 1)
print("tanh:   ", tanh(z).round(3))      # espremido em (-1, 1)
print("relu:   ", relu(z).round(3))      # negativo -> 0, positivo passa

# ---------- Softmax: logits -> probabilidades ----------
logits = np.array([2.0, 1.0, 0.1])       # pontuações cruas da rede
probs = softmax(logits)
print(f"\nlogits {logits} -> softmax {probs.round(2)} (soma = {probs.sum():.1f})")
# num classificador de dígitos seriam 10 logits, um por dígito

# ---------- O vanishing gradient, ao vivo ----------
# O gradiente da sigmoid é s*(1-s). Veja o valor em vários pontos:
def grad_sigmoid(z):
    s = sigmoid(z)
    return s * (1 - s)


print("\ngradiente da sigmoid:")
for ponto in [0, 2, 5, 10]:
    print(f"  em z={ponto:>2}: {grad_sigmoid(np.array(ponto)):.6f}")
# em z=10 o gradiente é ~0.000045 — praticamente ZERO.
# Numa rede funda, esses quase-zeros se MULTIPLICAM camada após camada
# (regra da cadeia, aula 4) e o sinal de aprendizado evapora.

print("\ngradiente da ReLU (lado positivo): 1.0 — constante, nunca evapora.")
print("por isso a ReLU é a default do deep learning moderno.")

# ---------- A receita prática ----------
# hidden layers -> ReLU | saída binária -> sigmoid
# saída multi-classe -> softmax | regressão -> sem activation

# ---------- Desafio ----------
# 1. Implemente a Leaky ReLU: z se z > 0, senão 0.01 * z.
#    Qual o gradiente dela no lado negativo? Por que isso "salva" neurônios mortos?
# 2. Passe [10, 10, 10] no softmax. Por que dá [1/3, 1/3, 1/3]?
