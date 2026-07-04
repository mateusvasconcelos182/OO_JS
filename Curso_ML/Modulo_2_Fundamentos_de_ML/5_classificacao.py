# Aula 5 — Classificação: logistic regression do zero + métricas
# Rode com: python3 5_classificacao.py
import numpy as np

np.random.seed(42)

# ---------- Dataset: horas de estudo -> passou (1) / reprovou (0) ----------
n_alunos = 200
horas = np.random.uniform(0, 10, n_alunos)
# regra "verdadeira" escondida: quem estuda mais tem mais chance de passar
prob_real = 1 / (1 + np.exp(-(1.5 * horas - 6)))
passou = (np.random.rand(n_alunos) < prob_real).astype(float)   # labels 0/1

# train/test split (Aula 2)
corte = int(0.8 * n_alunos)
x_train, x_test = horas[:corte], horas[corte:]
y_train, y_test = passou[:corte], passou[corte:]
print(f"treino: {len(x_train)} alunos | teste: {len(x_test)} alunos")


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def cross_entropy(p, y):
    eps = 1e-12                       # evita log(0)
    p = np.clip(p, eps, 1 - eps)
    return -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))


# ---------- Training loop — MESMA estrutura da aula 4 ----------
w, b = 0.0, 0.0
lr = 0.1

for epoch in range(2000):
    p = sigmoid(w * x_train + b)          # 1. forward (linear + sigmoid)
    loss = cross_entropy(p, y_train)      # 2. loss
    erro = p - y_train                    # 3. backward (mesma forma da aula 4!)
    grad_w = (erro * x_train).mean()
    grad_b = erro.mean()
    w -= lr * grad_w                      # 4. update
    b -= lr * grad_b
    if epoch % 400 == 0:
        print(f"epoch {epoch:4d} | loss = {loss:.4f}")

print(f"\naprendido: w={w:.2f}, b={b:.2f}  (regra real: w=1.5, b=-6)")

# ---------- Inferência ----------
for h in [2, 4, 6, 8]:
    p = sigmoid(w * h + b)
    veredito = "PASSA" if p >= 0.5 else "reprova"
    print(f"estudando {h}h -> {p * 100:.0f}% de chance -> {veredito}")


# ---------- Métricas no conjunto de TESTE ----------
def metricas(y_real, y_prev):
    acertos = (y_prev == y_real).sum()
    accuracy = acertos / len(y_real)
    # verdadeiros/falsos positivos e falsos negativos:
    vp = ((y_prev == 1) & (y_real == 1)).sum()
    fp = ((y_prev == 1) & (y_real == 0)).sum()
    fn = ((y_prev == 0) & (y_real == 1)).sum()
    precision = vp / (vp + fp) if (vp + fp) else 0.0
    recall = vp / (vp + fn) if (vp + fn) else 0.0
    return accuracy, precision, recall


previsoes_teste = (sigmoid(w * x_test + b) >= 0.5).astype(float)
acc, prec, rec = metricas(y_test, previsoes_teste)
print(f"\nno TESTE -> accuracy: {acc:.0%} | precision: {prec:.0%} | recall: {rec:.0%}")

# ---------- A armadilha da accuracy (classes desbalanceadas) ----------
# Dataset onde só 2% é fraude:
y_fraude = np.zeros(1000)
y_fraude[:20] = 1
# "Modelo" preguiçoso que responde SEMPRE "não é fraude":
y_preguica = np.zeros(1000)
acc, prec, rec = metricas(y_fraude, y_preguica)
print(f"\nmodelo preguiçoso -> accuracy: {acc:.0%}  <- parece ótimo!")
print(f"                     recall:   {rec:.0%}  <- pegou ZERO fraudes. Inútil.")
print("moral: com classes desbalanceadas, olhe precision/recall, não accuracy.")

# ---------- Desafio ----------
# 1. Mude o threshold de 0.5 para 0.3 e recalcule precision/recall no teste.
#    O que aconteceu com cada uma? (threshold menor = modelo mais "paranóico")
# 2. Reduza o treino para 20 alunos. As métricas de teste pioram? Por quê?
