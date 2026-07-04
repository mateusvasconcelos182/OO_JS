# Aula 5 — PyTorch básico: tensors, autograd e o XOR de novo (agora fácil)
# Rode com: python3 5_pytorch_basico.py
import torch
import torch.nn as nn

torch.manual_seed(7)   # o np.random.seed do PyTorch

# ---------- Tensors: numpy com superpoderes ----------
t = torch.tensor([[1.0, 2.0], [3.0, 4.0]])
print(t.shape)            # torch.Size([2, 2])
print(t + 10)             # vetorizado, igual numpy
print(t @ t)              # matmul, igual numpy
print(t.mean(), t.max())

# ---------- Autograd: a aula 4 inteira em 3 linhas ----------
w = torch.tensor(2.0, requires_grad=True)   # "rastreie w"
loss = (w * 3 - 12) ** 2                    # forward: PyTorch grava as operações
loss.backward()                             # backprop automático!
print(f"\nloss = {loss.item():.1f}, gradiente ∂loss/∂w = {w.grad.item():.1f}")
# conferindo na mão: loss = (3w-12)², dloss/dw = 2*(3w-12)*3 = 6*(6-12) = -36 ✓


# ---------- O XOR da aula 4, agora com o framework ----------
class MinhaRede(nn.Module):                 # classe, herança, __init__: Módulo 1!
    def __init__(self):
        super().__init__()
        self.camada1 = nn.Linear(2, 4)      # W1(2x4) + b1, já inicializados
        self.camada2 = nn.Linear(4, 1)      # W2(4x1) + b2

    def forward(self, x):
        h = torch.relu(self.camada1(x))
        return self.camada2(h)              # logits crus (a loss aplica a sigmoid)


X = torch.tensor([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=torch.float32)
y = torch.tensor([[0], [1], [1], [0]], dtype=torch.float32)

modelo = MinhaRede()
loss_fn = nn.BCEWithLogitsLoss()            # sigmoid + cross-entropy, estável
otimizador = torch.optim.Adam(modelo.parameters(), lr=0.05)

# O training loop canônico — compare linha a linha com a aula 4:
for epoch in range(1000):
    logits = modelo(X)                      # 1. forward
    loss = loss_fn(logits, y)               # 2. loss
    otimizador.zero_grad()                  #    zera gradientes (bug clássico é esquecer!)
    loss.backward()                         # 3. backward (era o bloco gigante da aula 4)
    otimizador.step()                       # 4. update (era W -= lr * dW ...)

    if epoch % 200 == 0:
        print(f"epoch {epoch:4d} | loss = {loss.item():.4f}")

# ---------- Resultado ----------
with torch.no_grad():                       # inferência: sem rastrear gradientes
    probs = torch.sigmoid(modelo(X))
print("\nx1 x2 | prob   | previsto")
for i in range(4):
    print(f" {X[i,0]:.0f}  {X[i,1]:.0f} | {probs[i,0]:.4f} |    {int(probs[i,0] >= 0.5)}")

n_params = sum(p.numel() for p in modelo.parameters())
print(f"\nparâmetros treinados: {n_params}")
print("mesma rede, mesmo aprendizado — mas o backprop veio de graça.")

# ---------- Desafio ----------
# 1. Comente o otimizador.zero_grad() e rode. O que acontece com a loss? Por quê?
# 2. Troque Adam por torch.optim.SGD (o gradient descent puro que você
#    implementou). Precisa de mais epochs? Ajuste o lr.
# 3. print(modelo.camada1.weight) — olhe os pesos aprendidos e o .grad deles.
