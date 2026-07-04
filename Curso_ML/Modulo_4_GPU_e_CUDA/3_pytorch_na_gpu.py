# Aula 3 — O padrão device: código que roda com ou sem GPU
# Rode com: python3 3_pytorch_na_gpu.py
# (funciona em qualquer máquina; com GPU NVIDIA, acelera sozinho)
import torch
import torch.nn as nn

# ---------- O padrão universal ----------
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"device escolhido: {device}")

if device == "cuda":
    print(f"GPU: {torch.cuda.get_device_name(0)}")
    vram_total = torch.cuda.get_device_properties(0).total_memory / 1024**3
    print(f"VRAM total: {vram_total:.1f} GB")
else:
    print("sem GPU CUDA nesta máquina — rodando em CPU.")
    print("(rode este mesmo script numa instância GPU no Módulo 6 e compare!)")


# ---------- Modelo e dados vão para o device ----------
class RedePequena(nn.Module):
    def __init__(self):
        super().__init__()
        self.rede = nn.Sequential(
            nn.Linear(100, 64), nn.ReLU(), nn.Linear(64, 10),
        )

    def forward(self, x):
        return self.rede(x)


modelo = RedePequena().to(device)               # pesos -> device
x = torch.randn(32, 100, device=device)         # nasce direto no device
y_alvo = torch.randint(0, 10, (32,), device=device)

# onde estão os tensores?
print(f"\npesos da 1a camada em: {modelo.rede[0].weight.device}")
print(f"batch de entrada em:   {x.device}")

# ---------- Um passo de treino, rodando inteiro no device ----------
loss_fn = nn.CrossEntropyLoss()
otimizador = torch.optim.Adam(modelo.parameters())

logits = modelo(x)
loss = loss_fn(logits, y_alvo)
otimizador.zero_grad()
loss.backward()
otimizador.step()
print(f"um passo de treino ok | loss = {loss.item():.4f}")   # .item() -> float na CPU

# ---------- O erro clássico, provocado de propósito ----------
if device == "cuda":
    try:
        x_esquecido_na_cpu = torch.randn(32, 100)     # ops, sem .to(device)
        modelo(x_esquecido_na_cpu)
    except RuntimeError as e:
        print(f"\no erro mais famoso do PyTorch:\n  {str(e).splitlines()[0]}")
        print("tradução: modelo na GPU, dados na CPU. Faltou um .to(device).")

# ---------- Salvando e carregando (portável entre CPU e GPU) ----------
torch.save(modelo.state_dict(), "modelo_teste.pt")
modelo2 = RedePequena()
modelo2.load_state_dict(torch.load("modelo_teste.pt", map_location=device))
print("\nmodelo salvo e recarregado com map_location — funciona treinado")
print("na GPU da AWS e carregado no seu notebook sem GPU.")

import os
os.remove("modelo_teste.pt")   # limpeza

# ---------- Desafio ----------
# 1. Sem GPU aqui? Suba este script no Google Colab (GPU T4 grátis) e rode:
#    colab.research.google.com -> Runtime -> Change runtime type -> T4 GPU
# 2. Modifique o script da aula 6 do Módulo 3 (MNIST) para usar o padrão device.
#    São 3 linhas: o device, modelo.to(device), e imagens/labels.to(device).
#    (Confira depois: o train.py do Projeto_Final faz exatamente isso.)
