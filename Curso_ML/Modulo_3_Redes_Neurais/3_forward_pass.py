# Aula 3 — Forward pass: uma rede 2 -> 2 -> 1 em numpy puro
# Rode com: python3 3_forward_pass.py
import numpy as np


def relu(z):
    return np.maximum(0, z)


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


# ---------- Uma camada = UMA multiplicação de matrizes ----------
X = np.random.rand(5, 3)          # 5 amostras, 3 features
W = np.random.randn(3, 4) * 0.5   # camada com 4 neurônios (coluna = neurônio)
b = np.zeros(4)
Z = X @ W + b                     # (5,3) @ (3,4) = (5,4) — 5 amostras x 4 neurônios
print(f"(5,3) @ (3,4) + (4,) = {Z.shape}  <- camada inteira, zero loops")

# ---------- A rede que resolve o XOR ----------
# Arquitetura: 2 entradas -> 2 neurônios ReLU -> 1 saída sigmoid
# Pesos escolhidos A MÃO (na próxima aula a rede aprende sozinha):
W1 = np.array([[1.0, 1.0],
               [1.0, 1.0]])
b1 = np.array([0.0, -1.0])
# h1 = relu(x1 + x2)      "quantos 1s chegaram?"
# h2 = relu(x1 + x2 - 1)  "chegaram os DOIS?"

W2 = np.array([[10.0],
               [-20.0]])
b2 = np.array([-5.0])
# saída = sigmoid(10*h1 - 20*h2 - 5): dispara se h1=1, mas h2 cancela quando h1=2


def forward(X):
    Z1 = X @ W1 + b1        # camada 1: linear
    H = relu(Z1)            # camada 1: activation
    Z2 = H @ W2 + b2        # camada 2: linear
    return sigmoid(Z2), H   # camada 2: activation (probabilidade)


X_xor = np.array([[0, 0],
                  [0, 1],
                  [1, 0],
                  [1, 1]], dtype=float)
y_esperado = [0, 1, 1, 0]

probs, H = forward(X_xor)
print("\nXOR com uma rede de DUAS camadas:")
print("x1 x2 | h1 h2 | prob   | previsto | esperado")
for i in range(4):
    p = probs[i, 0]
    prev = int(p >= 0.5)
    print(f" {X_xor[i,0]:.0f}  {X_xor[i,1]:.0f} |  {H[i,0]:.0f}  {H[i,1]:.0f} | "
          f"{p:.4f} |    {prev}     |    {y_esperado[i]}")

acertou = all(int(probs[i, 0] >= 0.5) == y_esperado[i] for i in range(4))
print(f"\nresolveu o XOR? {acertou}")
print("o 'impossível' da aula 1 caiu com UMA hidden layer. 🎉")

# O truque: a hidden layer REMAPEIA o problema. No espaço (h1, h2) os pontos
# do XOR viram linearmente separáveis, e aí a camada de saída dá conta.
# Deep learning é isso: cada camada transforma os dados num espaço mais fácil.

# ---------- Contando parâmetros ----------
n_params = W1.size + b1.size + W2.size + b2.size
print(f"\nesta rede tem {n_params} parâmetros. O GPT-4 tem ~1.8 trilhão.")

# ---------- Desafio ----------
# 1. Troque os pesos "de fábrica" por aleatórios (np.random.randn) e rode.
#    A rede erra o XOR — sem treino, pesos aleatórios são só palpite.
# 2. Adicione uma amostra (0.9, 0.1) e veja a probabilidade. A rede
#    generaliza para pontos que não são exatamente 0/1?
