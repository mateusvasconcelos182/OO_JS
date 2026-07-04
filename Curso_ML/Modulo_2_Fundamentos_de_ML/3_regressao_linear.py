# Aula 3 — Regressão linear: modelo, loss (MSE) e busca de força bruta
# Rode com: python3 3_regressao_linear.py
import numpy as np

np.random.seed(42)   # trava o aleatório para o resultado ser reproduzível

# ---------- Dataset sintético: área (m²) -> preço (R$) ----------
# Geramos casas com uma regra "verdadeira" escondida + ruído:
#   preço = 3000 * área + 50000 + ruído
# O objetivo do modelo é REDESCOBRIR o 3000 e o 50000 só olhando os dados.
n_casas = 100
areas = np.random.uniform(40, 250, n_casas)              # áreas entre 40 e 250 m²
ruido = np.random.normal(0, 20_000, n_casas)             # a vida real tem ruído
precos = 3000 * areas + 50_000 + ruido

print(f"dataset: {n_casas} casas | X shape {areas.shape}, y shape {precos.shape}")
print(f"exemplo: casa de {areas[0]:.0f} m² vendida por R$ {precos[0]:,.0f}")


# ---------- O modelo: previsão = w * área + b ----------
def prever(areas, w, b):
    return w * areas + b       # vetorizado: prevê TODAS as casas de uma vez


# ---------- A loss function: MSE ----------
def mse(y_previsto, y_real):
    return ((y_previsto - y_real) ** 2).mean()


# ---------- Chutando na mão ----------
for w, b in [(1000, 0), (2000, 0), (3000, 0), (3000, 50_000)]:
    loss = mse(prever(areas, w, b), precos)
    print(f"w={w:>5}, b={b:>6} -> loss = {loss:,.0f}")
# repare: quanto mais perto da regra verdadeira (3000, 50000), menor a loss

# ---------- Busca de força bruta ----------
# Testamos uma grade de combinações e guardamos a melhor.
melhor = {"w": None, "b": None, "loss": float("inf")}

for w in np.linspace(1000, 5000, 81):          # 81 valores de w
    for b in np.linspace(0, 100_000, 51):      # x 51 valores de b = 4131 combinações
        loss = mse(prever(areas, w, b), precos)
        if loss < melhor["loss"]:
            melhor = {"w": w, "b": b, "loss": loss}

print(f"\nmelhor combinação encontrada: w={melhor['w']:.0f}, b={melhor['b']:.0f}")
print(f"(a regra verdadeira era        w=3000, b=50000)")

# ---------- Usando o modelo treinado (inferência!) ----------
casa_nova = 150   # m²
estimativa = prever(casa_nova, melhor["w"], melhor["b"])
print(f"\ncasa de {casa_nova} m² -> preço estimado: R$ {estimativa:,.0f}")

# ---------- Por que força bruta NÃO escala ----------
# 2 parâmetros, ~80 valores cada  -> 6.400 combinações. OK.
# Uma rede neural pequena tem 100.000 parâmetros -> 80^100000 combinações.
# (Mais que átomos no universo.) Precisamos de algo mais esperto:
# GRADIENT DESCENT — próxima aula.

# ---------- Desafio ----------
# 1. Mude o ruído para 0 e veja a busca cravar w=3000, b=50000.
# 2. Aumente o ruído para 100_000. O que acontece com a loss mínima? Por quê?
