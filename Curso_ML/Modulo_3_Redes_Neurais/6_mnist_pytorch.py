# Aula 6 — MNIST: classificador de dígitos completo em PyTorch (roda em CPU)
# Rode com: python3 6_mnist_pytorch.py
# Na primeira execução o torchvision baixa o dataset (~12 MB) para ./data
import time

import torch
import torch.nn as nn
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

torch.manual_seed(0)

# ---------- Dataset ----------
# ToTensor converte a imagem para tensor float 0-1 (a normalização de imagens!)
transform = transforms.ToTensor()
treino = datasets.MNIST("data", train=True, download=True, transform=transform)
teste = datasets.MNIST("data", train=False, download=True, transform=transform)
print(f"treino: {len(treino)} imagens | teste: {len(teste)} imagens")

# mini-batches de 64, embaralhados a cada epoch
loader_treino = DataLoader(treino, batch_size=64, shuffle=True)
loader_teste = DataLoader(teste, batch_size=256)


# ---------- O modelo ----------
class ClassificadorDeDigitos(nn.Module):
    def __init__(self):
        super().__init__()
        self.rede = nn.Sequential(          # jeito compacto de empilhar camadas
            nn.Flatten(),                   # imagem 28x28 -> vetor de 784
            nn.Linear(784, 128),
            nn.ReLU(),
            nn.Dropout(0.2),                # anti-overfitting (Módulo 2, aula 6)
            nn.Linear(128, 10),             # 10 logits, um por dígito
        )

    def forward(self, x):
        return self.rede(x)


modelo = ClassificadorDeDigitos()
n_params = sum(p.numel() for p in modelo.parameters())
print(f"modelo com {n_params:,} parâmetros")

loss_fn = nn.CrossEntropyLoss()             # softmax + cross-entropy multi-classe
otimizador = torch.optim.Adam(modelo.parameters(), lr=0.001)

# ---------- Treino ----------
inicio = time.perf_counter()
for epoch in range(3):
    modelo.train()                          # modo treino (dropout LIGADO)
    for i, (imagens, labels) in enumerate(loader_treino):
        logits = modelo(imagens)            # 1. forward
        loss = loss_fn(logits, labels)      # 2. loss
        otimizador.zero_grad()
        loss.backward()                     # 3. backward
        otimizador.step()                   # 4. update
        if i % 300 == 0:
            print(f"epoch {epoch} | batch {i:3d}/{len(loader_treino)} | loss {loss.item():.4f}")

tempo_treino = time.perf_counter() - inicio
print(f"\ntreino levou {tempo_treino:.1f}s na CPU  <- anote! É a régua do Módulo 4.")

# ---------- Avaliação no teste ----------
modelo.eval()                               # modo avaliação (dropout DESLIGADO)
acertos = 0
erros_exemplo = []
with torch.no_grad():                       # inferência: sem gradientes
    for imagens, labels in loader_teste:
        logits = modelo(imagens)
        previsoes = logits.argmax(dim=1)    # o logit mais alto = classe prevista
        acertos += (previsoes == labels).sum().item()
        for img, prev, real in zip(imagens, previsoes, labels):
            if prev != real and len(erros_exemplo) < 3:
                erros_exemplo.append((img, prev.item(), real.item()))

accuracy = acertos / len(teste)
print(f"accuracy no teste: {accuracy:.2%} ({acertos}/{len(teste)})")

# ---------- Olhando alguns erros (em arte ASCII!) ----------
for img, prev, real in erros_exemplo:
    print(f"\nera {real}, a rede disse {prev}:")
    pixels = img.squeeze()                  # (1,28,28) -> (28,28)
    for linha in pixels[::2]:               # metade das linhas para caber no terminal
        print("".join(" .:-=+*#%@"[int(p * 9)] for p in linha))

# ---------- Desafio ----------
# 1. Suba para 5 epochs. A accuracy melhora quanto? E o tempo?
# 2. Aumente a hidden layer para 512. Mais parâmetros = melhor? Sempre?
# 3. Remova o Dropout e treine 10 epochs. Compare accuracy de treino vs teste —
#    consegue ver o overfitting aparecendo?
