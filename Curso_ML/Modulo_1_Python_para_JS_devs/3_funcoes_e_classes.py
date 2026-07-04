# Aula 3 — Funções e classes em Python (para quem já sabe OO em JS)
# Rode com: python3 3_funcoes_e_classes.py

# ---------- Funções ----------
def somar(a, b=10):            # def = function; b tem valor default
    return a + b

print(somar(5))                # 15
print(somar(5, 3))             # 8

# lambda = arrow function (só para expressões simples)
dobrar = lambda x: x * 2
print(dobrar(21))              # 42

# ---------- Keyword arguments — a cara do código de ML ----------
def treinar(dataset, epochs=10, learning_rate=0.01, use_gpu=False):
    modo = "GPU" if use_gpu else "CPU"     # ternário: valor_se if cond else valor_senao
    return f"treinando {dataset} por {epochs} epochs (lr={learning_rate}) na {modo}"

# nomear os argumentos deixa a chamada legível — você verá isso em TODO tutorial
print(treinar("mnist", epochs=50, use_gpu=True))

# ---------- Classes ----------
class Tenis:
    def __init__(self, modelo, cor):   # __init__ = constructor
        self.modelo = modelo           # self = this, mas explícito
        self.cor = cor

    def descrever(self):               # todo método recebe self
        return f"{self.modelo} na cor {self.cor}"


allstar = Tenis("All Star", "Branco") # sem "new"!
print(allstar.descrever())
print(type(allstar))

# ---------- Herança ----------
class TenisDeCorrida(Tenis):                 # (Tenis) = extends Tenis
    def __init__(self, modelo, cor, peso_gramas):
        super().__init__(modelo, cor)        # super() igual JS
        self.peso_gramas = peso_gramas

    def descrever(self):                     # override
        base = super().descrever()
        return f"{base}, pesando {self.peso_gramas}g"


pegasus = TenisDeCorrida("Pegasus", "Preto", 260)
print(pegasus.descrever())
print(isinstance(pegasus, Tenis))            # True — instanceof do Python

# ---------- Prévia do PyTorch (Módulo 3) ----------
# Um modelo de rede neural é só uma classe assim:
#
# class MinhaRede(nn.Module):
#     def __init__(self):
#         super().__init__()
#         self.camada = nn.Linear(10, 1)
#     def forward(self, x):
#         return self.camada(x)
#
# Você JÁ entende essa estrutura. O resto é aprender o que nn.Linear faz.

# ---------- Desafio ----------
# 1. Crie uma classe Retangulo com __init__(self, base, altura) e um
#    método area(). Depois uma classe Quadrado que herda dela.
# 2. Escreva uma função media(*args) que aceita qualquer quantidade de
#    números e devolve a média deles. Dica: sum(args) / len(args)
