# Aula 1 — Sintaxe básica: Python para quem vem do JavaScript

Por que Python? Praticamente **todo o ecossistema de ML é em Python**: numpy,
PyTorch, TensorFlow, scikit-learn, o SDK do SageMaker... Você não precisa virar
expert — precisa do suficiente para ler e escrever código de ML.

A boa notícia: você já sabe programar. Só muda a roupa.

## As 5 diferenças que mais pegam quem vem do JS

### 1. Blocos por indentação, não por chaves

```js
// JavaScript
if (idade >= 18) {
    console.log("maior de idade");
}
```

```python
# Python — a indentação (4 espaços) É a chave. Sem { }
if idade >= 18:
    print("maior de idade")
```

Errar a indentação em Python é erro de sintaxe, não só feiúra.

### 2. Sem `let`/`const`, sem `;`

```python
nome = "Mateus"     # cria a variável direto
idade = 25          # sem ponto e vírgula
PI = 3.14159        # "constante" é só convenção: MAIÚSCULAS
```

### 3. `print()` no lugar de `console.log()`

```python
print("olá")
print(f"olá, {nome}, você tem {idade} anos")  # f-string = template literal do JS
```

A `f-string` (`f"..."`) é o equivalente do `` `olá, ${nome}` `` do JS.

### 4. Nomes em `snake_case`, não `camelCase`

```python
minha_variavel = 10       # convenção Python (PEP 8)
def calcular_media(): ... # funções também
class MinhaClasse: ...    # classes continuam em PascalCase, igual JS
```

### 5. Booleanos e "nulo" com nomes diferentes

| JavaScript | Python |
|------------|--------|
| `true` / `false` | `True` / `False` (maiúscula!) |
| `null` / `undefined` | `None` |
| `&&` / `\|\|` / `!` | `and` / `or` / `not` |
| `===` | `==` (Python não tem coerção maluca, `==` já compara direito) |

## Tipos de dado básicos

```python
inteiro = 42            # int
decimal = 3.14          # float  (em ML, quase tudo é float!)
texto = "olá"           # str
verdade = True          # bool
nada = None             # NoneType

type(inteiro)           # <class 'int'> — como typeof, mas melhor
```

Detalhe importante para ML: Python separa `int` de `float` (JS só tem `number`).
Divisão `/` sempre devolve float; `//` é divisão inteira.

```python
7 / 2    # 3.5
7 // 2   # 3
7 % 2    # 1  (resto, igual JS)
2 ** 10  # 1024 (potência — no JS é ** também)
```

## Condicionais e loops

```python
# if / elif / else  (elif = else if)
if nota >= 9:
    print("A")
elif nota >= 7:
    print("B")
else:
    print("C")

# for ... in range — o "for clássico" do JS
for i in range(5):        # 0, 1, 2, 3, 4
    print(i)

# for ... in sobre uma lista — igual for...of do JS
for fruta in ["maçã", "banana"]:
    print(fruta)

# while é igualzinho
while contador < 10:
    contador += 1         # não existe contador++ em Python!
```

## Pratique

Rode o arquivo desta aula:

```bash
python3 1_sintaxe_basica.py
```

Depois modifique: mude valores, quebre a indentação de propósito para ver o erro,
adicione um `elif` novo.
