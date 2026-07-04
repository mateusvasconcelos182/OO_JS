# Aula 3 — Funções e classes

Você já domina OO em JavaScript (é o tema deste repositório!). Em Python os
conceitos são os mesmos — muda a sintaxe.

## Funções

```js
// JavaScript
function somar(a, b = 10) {
    return a + b;
}
const dobrar = (x) => x * 2;
```

```python
# Python
def somar(a, b=10):        # def no lugar de function; default igual
    return a + b

dobrar = lambda x: x * 2   # lambda = arrow function (só para casos simples)
```

### Argumentos nomeados (keyword arguments)

Python deixa você chamar a função nomeando os parâmetros — muito usado em ML,
onde as funções têm dezenas de opções:

```python
def treinar(dataset, epochs=10, learning_rate=0.01, use_gpu=False):
    ...

treinar(dados, epochs=50, use_gpu=True)   # claro e legível
```

Quando você vir `model.fit(X, y, epochs=5, batch_size=32)` num tutorial,
são keyword arguments.

### `*args` e `**kwargs` (o rest/spread do Python)

```python
def exemplo(*args, **kwargs):
    # args   = tuple com os argumentos posicionais extras
    # kwargs = dict com os argumentos nomeados extras
    ...
```

## Classes

Compare com o que você estudou no Modulo_9 deste repo:

```js
// JavaScript (Modulo_9/1_classe)
class Tenis {
    constructor(modelo, cor) {
        this.modelo = modelo;
        this.cor = cor;
    }
    descrever() {
        return `${this.modelo} na cor ${this.cor}`;
    }
}
const allstar = new Tenis("All Star", "Branco");
```

```python
# Python
class Tenis:
    def __init__(self, modelo, cor):   # __init__ = constructor
        self.modelo = modelo           # self = this (mas é EXPLÍCITO)
        self.cor = cor

    def descrever(self):               # todo método recebe self como 1º parâmetro
        return f"{self.modelo} na cor {self.cor}"

allstar = Tenis("All Star", "Branco") # sem new!
print(allstar.descrever())
```

As três pegadinhas:

1. **`__init__`** é o constructor (dois underscores de cada lado — "dunder");
2. **`self`** é o `this`, mas você precisa declará-lo como primeiro parâmetro
   de todo método;
3. **Não existe `new`** — chamar a classe já cria a instância.

## Herança

```python
class TenisDeCorrida(Tenis):                # extends
    def __init__(self, modelo, cor, peso):
        super().__init__(modelo, cor)       # super() igual JS
        self.peso = peso
```

## Por que isso importa para ML?

No PyTorch (Módulo 3), **todo modelo de rede neural é uma classe** que herda de
`nn.Module`:

```python
class MinhaRede(nn.Module):          # herança
    def __init__(self):
        super().__init__()           # super() obrigatório
        self.camada = nn.Linear(10, 1)

    def forward(self, x):            # método que define o fluxo dos dados
        return self.camada(x)
```

Se você entende classes (e você entende!), já está pronto para ler PyTorch.

## Pratique

```bash
python3 3_funcoes_e_classes.py
```
