# Aula 2 — list, dict, tuple, set (comparando com JS)
# Rode com: python3 2_estruturas_de_dados.py

# ---------- list = array do JS ----------
notas = [8.5, 9.0, 7.5, 10.0]
print(notas[0])       # primeiro
print(notas[-1])      # ÚLTIMO — índice negativo conta do fim
print(len(notas))     # len() no lugar de .length

notas.append(6.0)     # push
print(notas)
ultima = notas.pop()  # pop
print(f"removida: {ultima} -> {notas}")

# ---------- slicing: [inicio:fim:passo] ----------
numeros = list(range(10))       # [0..9]
print(numeros[2:5])             # [2, 3, 4]
print(numeros[:3])              # 3 primeiros
print(numeros[5:])              # do 5 em diante
print(numeros[::2])             # de 2 em 2
print(numeros[::-1])            # invertida
# Em ML: "dataset[:800]" = primeiros 800 exemplos para treino,
#        "dataset[800:]" = o resto para teste. Você verá isso no Módulo 2!

# ---------- list comprehension = map/filter ----------
dobrados = [n * 2 for n in numeros]                 # .map(n => n*2)
pares = [n for n in numeros if n % 2 == 0]          # .filter(...)
pares_dobrados = [n * 2 for n in numeros if n % 2 == 0]
print(dobrados)
print(pares)
print(pares_dobrados)

# soma e média — funções prontas
print(f"soma: {sum(numeros)}, média: {sum(numeros) / len(numeros)}")

# ---------- dict = objeto do JS ----------
aluno = {
    "nome": "Mateus",
    "notas": [8.5, 9.0],
    "aprovado": True,
}
print(aluno["nome"])            # acesso com colchetes, sempre
aluno["idade"] = 25             # nova chave
print(aluno.get("email"))       # None, sem erro

for chave, valor in aluno.items():   # como Object.entries + destructuring
    print(f"  {chave} = {valor}")

# dict típico de ML: configuração de treino
config = {"learning_rate": 0.01, "epochs": 10, "batch_size": 32}
print(f"vou treinar por {config['epochs']} epochs")

# ---------- tuple = lista imutável ----------
shape = (60000, 28, 28)   # formato de um dataset: 60 mil imagens 28x28
imagens, altura, largura = shape     # unpacking (destructuring)
print(f"{imagens} imagens de {altura}x{largura} pixels")

# ---------- set + operador in ----------
tags = {"ml", "python", "aws"}
print("ml" in tags)          # True
print(3 in numeros)          # True
print("nome" in aluno)       # True (checa as CHAVES)

# ---------- Desafio ----------
# 1. Crie uma lista com as temperaturas da semana e use list comprehension
#    para criar outra lista só com as acima de 25 graus.
# 2. Separe `numeros` em duas listas usando slicing: 70% primeiros / 30% finais.
