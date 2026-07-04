# Aula 1 — Neurônio artificial e perceptron
# Rode com: python3 1_neuronio_e_perceptron.py
import numpy as np

# ---------- Um neurônio: soma ponderada + activation ----------
x = np.array([0.5, 0.8, 0.2])       # entradas (features)
w = np.array([0.4, -0.6, 0.9])      # pesos (o que o treino ajusta)
b = 0.1                             # bias

z = np.dot(w, x) + b                # w1*x1 + w2*x2 + w3*x3 + b
saida = 1 / (1 + np.exp(-z))        # activation sigmoid (Módulo 2, aula 5!)
print(f"soma ponderada z = {z:.3f} -> saída do neurônio = {saida:.3f}")


# ---------- Perceptron: activation degrau ----------
def perceptron(x, w, b):
    z = np.dot(w, x) + b
    return 1 if z > 0 else 0


# ---------- Portas lógicas com UM neurônio ----------
entradas = [(0, 0), (0, 1), (1, 0), (1, 1)]

print("\nAND com pesos [1,1] e bias -1.5:")
for a, b_in in entradas:
    r = perceptron(np.array([a, b_in]), np.array([1, 1]), -1.5)
    print(f"  {a} AND {b_in} = {r}")

print("\nOR com pesos [1,1] e bias -0.5:")
for a, b_in in entradas:
    r = perceptron(np.array([a, b_in]), np.array([1, 1]), -0.5)
    print(f"  {a} OR {b_in} = {r}")

# ---------- XOR: o problema impossível para 1 neurônio ----------
# XOR: 1 quando as entradas são DIFERENTES
# Vamos tentar por força bruta achar pesos que resolvam:
print("\nprocurando pesos para XOR com um único neurônio...")
xor_esperado = [0, 1, 1, 0]
achou = False
for w1 in np.linspace(-2, 2, 21):
    for w2 in np.linspace(-2, 2, 21):
        for bias in np.linspace(-2, 2, 21):
            saidas = [perceptron(np.array(e), np.array([w1, w2]), bias)
                      for e in entradas]
            if saidas == xor_esperado:
                achou = True
print(f"encontrou? {achou}")   # False — 9261 combinações e NENHUMA resolve
print("XOR não é linearmente separável: nenhuma reta separa os 4 pontos.")
print("solução: EMPILHAR neurônios em camadas -> aulas 3 e 4.")

# ---------- Desafio ----------
# 1. Monte a porta NAND (NOT AND) escolhendo pesos e bias na mão.
#    Dica: inverta os sinais do AND.
# 2. Curiosidade: XOR = (a OR b) AND (a NAND b). Ou seja, com DUAS camadas
#    de perceptrons o XOR sai. Tente compor isso com as funções acima!
