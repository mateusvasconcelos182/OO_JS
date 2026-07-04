# Aula 4 — Backpropagation: a rede aprende o XOR do zero
# Rode com: python3 4_backpropagation.py
import numpy as np

np.random.seed(7)

# ---------- Dados: o XOR ----------
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
y = np.array([[0], [1], [1], [0]], dtype=float)
n = len(X)

# ---------- Rede: 2 -> 4 (ReLU) -> 1 (sigmoid) ----------
# (4 neurônios na hidden dão folga para o treino não travar)
W1 = np.random.randn(2, 4) * 0.8
b1 = np.zeros(4)
W2 = np.random.randn(4, 1) * 0.8
b2 = np.zeros(1)


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def cross_entropy(p, y):
    eps = 1e-12
    p = np.clip(p, eps, 1 - eps)
    return -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))


lr = 0.5
for epoch in range(3000):
    # ---------- 1. FORWARD (guardando os intermediários) ----------
    Z1 = X @ W1 + b1
    H = np.maximum(0, Z1)          # ReLU
    Z2 = H @ W2 + b2
    p = sigmoid(Z2)

    # ---------- 2. LOSS ----------
    loss = cross_entropy(p, y)

    # ---------- 3. BACKWARD (backpropagation!) ----------
    dZ2 = (p - y) / n              # erro na saída (cross-entropy + sigmoid)
    dW2 = H.T @ dZ2                # culpa dos pesos da camada 2
    db2 = dZ2.sum(axis=0)

    dH = dZ2 @ W2.T                # erro propagado para trás, através de W2
    dZ1 = dH * (Z1 > 0)            # através da ReLU: passa onde z>0, zera onde z<=0
    dW1 = X.T @ dZ1                # culpa dos pesos da camada 1
    db1 = dZ1.sum(axis=0)

    # ---------- 4. UPDATE (gradient descent, igual sempre) ----------
    W1 -= lr * dW1
    b1 -= lr * db1
    W2 -= lr * dW2
    b2 -= lr * db2

    if epoch % 500 == 0:
        print(f"epoch {epoch:4d} | loss = {loss:.4f}")

# ---------- Resultado ----------
print("\nx1 x2 | prob   | previsto | esperado")
previsoes = (p >= 0.5).astype(int)
for i in range(n):
    print(f" {X[i,0]:.0f}  {X[i,1]:.0f} | {p[i,0]:.4f} |    {previsoes[i,0]}     |    {y[i,0]:.0f}")

acertou = (previsoes == y).all()
print(f"\naprendeu o XOR sozinha? {acertou}")
print("pesos aleatórios + forward + backprop + update. É ASSIM que toda rede")
print("neural aprende — do XOR ao ChatGPT, mudam só o tamanho e os dados.")

# ---------- Desafio ----------
# 1. Troque a seed para 0, 1, 2... Alguma trava (loss para de cair)? Isso é um
#    "mínimo local" / neurônios ReLU mortos — redes pequenas sofrem disso.
# 2. Reduza a hidden layer para 2 neurônios e rode várias seeds. Fica mais
#    fácil ou mais difícil de treinar? Por quê?
# 3. Imprima W1 e W2 aprendidos. Parecem com os que montamos NA MÃO na aula 3?
#    (Não precisam parecer — existem infinitas soluções válidas!)
