# Projeto Final — inference.py: como o endpoint carrega e usa o modelo
#
# O container de inferência do SageMaker procura estas funções de nome "mágico"
# (Módulo 6, aula 4). Não rodamos este arquivo na mão — o endpoint roda.
import os

import torch
import torch.nn as nn


# precisa da MESMA arquitetura do train.py para carregar os pesos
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


def model_fn(model_dir):
    """Chamada UMA vez, quando o endpoint sobe: como carregar o modelo."""
    device = "cuda" if torch.cuda.is_available() else "cpu"
    modelo = ClassificadorDeDigitos()
    caminho = os.path.join(model_dir, "model.pt")
    modelo.load_state_dict(torch.load(caminho, map_location=device))
    modelo.to(device)
    return modelo.eval()          # modo avaliação: dropout desligado


def predict_fn(dados, modelo):
    """Chamada a CADA request: recebe o array já desserializado, devolve a previsão.

    'dados' chega como numpy array (o default do container entende numpy/JSON)
    no shape (batch, 1, 28, 28) — imagens MNIST normalizadas 0-1.
    """
    device = next(modelo.parameters()).device
    x = torch.as_tensor(dados, dtype=torch.float32, device=device)
    with torch.no_grad():
        logits = modelo(x)
        return logits.argmax(dim=1).cpu().numpy()   # ex.: array([7, 2, 1])
