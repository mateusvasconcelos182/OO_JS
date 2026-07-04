# Aula 4 — Gradient descent: treinando a regressão linear de verdade
# Rode com: python3 4_gradient_descent.py
import numpy as np

np.random.seed(42)

# ---------- Mesmo dataset da aula 3 ----------
n_casas = 100
areas = np.random.uniform(40, 250, n_casas)
precos = 3000 * areas + 50_000 + np.random.normal(0, 20_000, n_casas)

# ---------- Normalização (Aula 2!) ----------
# Gradient descent SOFRE com features em escalas grandes (área ~100, preço ~500000):
# os gradientes ficam gigantes e o lr precisa ser minúsculo. Normalizar resolve.
x = (areas - areas.mean()) / areas.std()
y = (precos - precos.mean()) / precos.std()


def mse(y_prev, y_real):
    return ((y_prev - y_real) ** 2).mean()


# ---------- O training loop ----------
w, b = 0.0, 0.0          # começamos com um chute qualquer
learning_rate = 0.1      # o hyperparameter mais importante
n_epochs = 100

for epoch in range(n_epochs):
    # 1. FORWARD: prever com os parâmetros atuais
    previsao = w * x + b

    # 2. LOSS: medir o erro
    loss = mse(previsao, y)

    # 3. BACKWARD: calcular os gradientes (derivadas da loss)
    erro = previsao - y
    grad_w = 2 * (erro * x).mean()   # "se eu aumentar w, a loss muda quanto?"
    grad_b = 2 * erro.mean()

    # 4. UPDATE: dar um passo CONTRA o gradiente
    w = w - learning_rate * grad_w
    b = b - learning_rate * grad_b

    if epoch % 10 == 0 or epoch == n_epochs - 1:
        print(f"epoch {epoch:3d} | loss = {loss:.5f} | w = {w:+.4f} | b = {b:+.4f}")

# ---------- Comparando com a resposta "perfeita" ----------
# Nos dados normalizados, a solução ótima de w é a correlação entre x e y:
w_otimo = np.corrcoef(x, y)[0, 1]
print(f"\nw encontrado pelo gradient descent: {w:.4f}")
print(f"w ótimo (fórmula fechada):          {w_otimo:.4f}")
print("chegou lá sem testar 4 mil combinações — e escala para BILHÕES de parâmetros.")

# ---------- Usando o modelo (desnormalizando para o mundo real) ----------
area_nova = 150
x_novo = (area_nova - areas.mean()) / areas.std()
y_novo_norm = w * x_novo + b
preco_estimado = y_novo_norm * precos.std() + precos.mean()
print(f"\ncasa de {area_nova} m² -> R$ {preco_estimado:,.0f}")

# ---------- Desafio ----------
# 1. learning_rate = 0.001  -> a loss cai devagar. Quantas epochs até chegar perto?
# 2. learning_rate = 1.1    -> assista a loss EXPLODIR (divergência!).
# 3. Comente a normalização (use areas/precos direto) com lr=0.1 e veja o desastre.
#    Depois ache um lr que funcione sem normalizar (spoiler: é minúsculo).
