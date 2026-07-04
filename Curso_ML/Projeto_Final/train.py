# Projeto Final — train.py: o script de treino (script mode do SageMaker)
#
# O MESMO arquivo roda nos dois mundos:
#   local:     python3 train.py --epochs 1        (device: cpu, salva em ./model)
#   SageMaker: dentro do container GPU            (device: cuda, salva no S3)
#
# A mágica são os defaults vindos das variáveis de ambiente SM_* que o
# SageMaker injeta no container (Módulo 6, aula 1).
import argparse
import os
import time

import torch
import torch.nn as nn
from torch.utils.data import DataLoader
from torchvision import datasets, transforms


# ---------- O modelo (o mesmo do Módulo 3, aula 6) ----------
class ClassificadorDeDigitos(nn.Module):
    def __init__(self):
        super().__init__()
        self.rede = nn.Sequential(
            nn.Flatten(),
            nn.Linear(784, 128),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(128, 10),
        )

    def forward(self, x):
        return self.rede(x)


def main():
    # ---------- Argumentos: hyperparameters + caminhos do script mode ----------
    parser = argparse.ArgumentParser()
    parser.add_argument("--epochs", type=int, default=3)
    parser.add_argument("--batch-size", type=int, default=128)
    parser.add_argument("--lr", type=float, default=0.001)
    # SM_MODEL_DIR existe no container do SageMaker; local, usa ./model
    parser.add_argument("--model-dir",
                        default=os.environ.get("SM_MODEL_DIR", "./model"))
    # onde baixar/procurar o dataset (no SageMaker, um caminho efêmero serve)
    parser.add_argument("--data-dir",
                        default=os.environ.get("SM_CHANNEL_TRAINING", "./data"))
    args = parser.parse_args()

    # ---------- O padrão device (Módulo 4, aula 3) ----------
    device = "cuda" if torch.cuda.is_available() else "cpu"
    nome_gpu = f" ({torch.cuda.get_device_name(0)})" if device == "cuda" else ""
    print(f"device: {device}{nome_gpu}")
    print(f"config: epochs={args.epochs}, batch_size={args.batch_size}, lr={args.lr}")

    # ---------- Dados ----------
    transform = transforms.ToTensor()
    treino = datasets.MNIST(args.data_dir, train=True, download=True,
                            transform=transform)
    teste = datasets.MNIST(args.data_dir, train=False, download=True,
                           transform=transform)
    loader_treino = DataLoader(treino, batch_size=args.batch_size, shuffle=True,
                               num_workers=2, pin_memory=(device == "cuda"))
    loader_teste = DataLoader(teste, batch_size=512)

    # ---------- Modelo, loss, otimizador ----------
    modelo = ClassificadorDeDigitos().to(device)
    loss_fn = nn.CrossEntropyLoss()
    otimizador = torch.optim.Adam(modelo.parameters(), lr=args.lr)

    # ---------- Training loop (forward -> loss -> backward -> update) ----------
    for epoch in range(args.epochs):
        modelo.train()
        inicio = time.perf_counter()
        loss_acumulada = 0.0
        for imagens, labels in loader_treino:
            imagens = imagens.to(device)          # batch -> GPU (Módulo 4!)
            labels = labels.to(device)
            logits = modelo(imagens)
            loss = loss_fn(logits, labels)
            otimizador.zero_grad()
            loss.backward()
            otimizador.step()
            loss_acumulada += loss.item()
        duracao = time.perf_counter() - inicio

        # avaliação no teste a cada epoch
        modelo.eval()
        acertos = 0
        with torch.no_grad():
            for imagens, labels in loader_teste:
                imagens, labels = imagens.to(device), labels.to(device)
                acertos += (modelo(imagens).argmax(dim=1) == labels).sum().item()
        accuracy = acertos / len(teste)

        print(f"epoch {epoch + 1}/{args.epochs} | "
              f"loss média {loss_acumulada / len(loader_treino):.4f} | "
              f"accuracy teste {accuracy:.2%} | {duracao:.1f}s")

    # ---------- Salvar o modelo em model-dir ----------
    # No SageMaker, tudo que estiver aqui vira model.tar.gz no S3 automaticamente.
    os.makedirs(args.model_dir, exist_ok=True)
    caminho = os.path.join(args.model_dir, "model.pt")
    torch.save(modelo.state_dict(), caminho)
    print(f"modelo salvo em {caminho}")


if __name__ == "__main__":
    main()
