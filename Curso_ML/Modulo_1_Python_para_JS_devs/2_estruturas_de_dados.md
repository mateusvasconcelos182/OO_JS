# Aula 2 — Estruturas de dados: list, dict, tuple e set

Em ML você vai passar o dia inteiro manipulando coleções de números.
Antes do numpy, precisamos das estruturas nativas do Python.

## `list` — o array do JS

```python
notas = [8.5, 9.0, 7.5, 10.0]

notas[0]        # 8.5   — indexação igual JS
notas[-1]       # 10.0  — índice NEGATIVO conta do fim! (JS não tem isso)
len(notas)      # 4     — len() no lugar de .length
notas.append(6.0)   # push
notas.pop()         # pop
```

### Slicing — o superpoder que o JS não tem

```python
numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

numeros[2:5]    # [2, 3, 4]        — do índice 2 até antes do 5
numeros[:3]     # [0, 1, 2]        — do começo até antes do 3
numeros[5:]     # [5, 6, 7, 8, 9]  — do 5 até o fim
numeros[::2]    # [0, 2, 4, 6, 8]  — de 2 em 2
numeros[::-1]   # lista invertida!
```

Grave bem essa sintaxe `[inicio:fim:passo]` — o **numpy usa slicing o tempo todo**
para fatiar datasets ("me dê as 100 primeiras amostras", "só a coluna 2"...).

## List comprehension — o `.map()`/`.filter()` do Python

```js
// JavaScript
const dobrados = numeros.map(n => n * 2);
const pares = numeros.filter(n => n % 2 === 0);
```

```python
# Python
dobrados = [n * 2 for n in numeros]
pares = [n for n in numeros if n % 2 == 0]
# map + filter juntos:
pares_dobrados = [n * 2 for n in numeros if n % 2 == 0]
```

Leia assim: "*uma lista com `n * 2` para cada `n` em `numeros`, se `n` for par*".
Código de ML usa isso o tempo inteiro.

## `dict` — o objeto/Map do JS

```python
aluno = {
    "nome": "Mateus",
    "notas": [8.5, 9.0],
    "aprovado": True,
}

aluno["nome"]            # acesso é SEMPRE com colchetes (não existe aluno.nome)
aluno["idade"] = 25      # adicionar chave
aluno.get("email")       # None se não existir (em vez de explodir)
aluno.keys()             # como Object.keys()
aluno.values()           # como Object.values()
aluno.items()            # como Object.entries()

for chave, valor in aluno.items():
    print(chave, valor)
```

Em ML, dicts aparecem para tudo: configuração de treino
(`{"learning_rate": 0.01, "epochs": 10}`), métricas, hyperparameters do SageMaker...

## `tuple` — lista imutável

```python
ponto = (3, 5)           # não dá para alterar depois de criada
x, y = ponto             # destructuring! (em Python chama "unpacking")
```

Onde você vai ver tuples em ML: o **shape** (formato) de um array/tensor é sempre
uma tuple, tipo `(60000, 28, 28)` = 60 mil imagens de 28×28 pixels.

## `set` — igual ao Set do JS

```python
tags = {"ml", "python", "aws"}
"ml" in tags             # True — o operador `in` funciona em tudo
```

## O operador `in`

```python
3 in [1, 2, 3]              # True (lista)
"nome" in aluno             # True (checa CHAVES do dict)
"au" in "aula"              # True (substring)
```

## Pratique

```bash
python3 2_estruturas_de_dados.py
```
