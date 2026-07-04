# Aula 1 — Sintaxe básica de Python (comparando com JavaScript)
# Rode com: python3 1_sintaxe_basica.py

# ---------- Variáveis: sem let/const, sem ; ----------
nome = "Mateus"
idade = 25
altura = 1.75          # float — em ML quase tudo é float
programador = True     # True/False com maiúscula (no JS: true/false)
carro = None           # None é o null do Python

# ---------- print + f-string (template literal do JS) ----------
print(f"{nome} tem {idade} anos e {altura}m de altura")
print(f"2 elevado a 10 = {2 ** 10}")

# type() é o typeof do Python (mais preciso)
print(type(nome), type(idade), type(altura), type(programador), type(carro))

# ---------- Operadores que mudam de nome ----------
# JS:  &&   ||   !          Python: and  or  not
tem_ingresso = True
tem_documento = False
pode_entrar = tem_ingresso and tem_documento
print(f"pode entrar? {pode_entrar}")
print(f"não pode entrar? {not pode_entrar}")

# ---------- Divisões ----------
print(7 / 2)    # 3.5  -> divisão normal SEMPRE devolve float
print(7 // 2)   # 3    -> divisão inteira
print(7 % 2)    # 1    -> resto, igual JS

# ---------- if / elif / else — blocos por INDENTAÇÃO ----------
nota = 8.5
if nota >= 9:
    conceito = "A"
elif nota >= 7:          # elif = "else if"
    conceito = "B"
else:
    conceito = "C"
print(f"nota {nota} -> conceito {conceito}")

# ---------- for com range (o for clássico do JS) ----------
# range(5) gera 0,1,2,3,4 — o 5 fica de fora
for i in range(5):
    print(f"i = {i}")

# range(inicio, fim, passo)
for par in range(0, 11, 2):
    print(f"par: {par}")

# ---------- while ----------
contador = 0
while contador < 3:
    print(f"contador = {contador}")
    contador += 1        # NÃO existe contador++ em Python

# ---------- Desafio ----------
# 1. Crie uma variável "temperatura" e imprima "quente" se > 30,
#    "agradável" se entre 20 e 30, e "frio" abaixo de 20.
# 2. Use um for para imprimir a tabuada do 7.
