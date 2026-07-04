# Aula 5 — Classificação: logistic regression e métricas

Regressão prevê **números**. Agora vamos prever **categorias** — o tipo de
problema mais comum em ML (spam?, fraude?, qual dígito?, gato ou cachorro?).

## O problema desta aula

Prever se um aluno **passa (1) ou reprova (0)** no exame a partir de
**horas de estudo**. Duas classes → **classificação binária**.

## Por que não usar regressão linear direto?

`w*x + b` devolve qualquer número: 3.7, −12, 500... Mas queremos uma
**probabilidade entre 0 e 1** ("87% de chance de passar").

## A sigmoid: esmagando para (0, 1)

A função **sigmoid** pega qualquer número e o espreme para o intervalo (0, 1):

```python
def sigmoid(z):
    return 1 / (1 + np.exp(-z))
```

- `sigmoid(0)` = 0.5 (em cima do muro)
- `sigmoid(+grande)` → perto de 1
- `sigmoid(−grande)` → perto de 0

**Logistic regression** = regressão linear + sigmoid em cima:

```python
z = w * x + b               # parte linear (igual antes)
probabilidade = sigmoid(z)  # vira probabilidade
previsao = probabilidade >= 0.5   # decisão final: classe 1 se p >= 50%
```

Apesar do nome ter "regression", é um **classificador**. (Nomes históricos...)

> Guarde a sigmoid: no Módulo 3 ela reaparece como **activation function**
> de redes neurais.

## A loss de classificação: cross-entropy

MSE funciona mal com probabilidades. A loss padrão de classificação é a
**cross-entropy** (também chamada *log loss*):

```python
loss = -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))
```

A intuição importa mais que a fórmula:

- O label era 1 e o modelo disse p=0.99 → loss quase zero (acertou com confiança);
- O label era 1 e o modelo disse p=0.01 → loss **enorme** (errou com confiança —
  punição máxima!).

Cross-entropy pune a **confiança no erro**. É a loss do MNIST no Módulo 3 e de
praticamente todo classificador moderno.

E o treino? **Idêntico** ao da aula passada: forward → loss → backward → update.
Só trocamos a função de previsão e a loss. (Por uma bela coincidência matemática,
o gradiente tem exatamente a mesma forma: `erro = p - y`.)

## Métricas: como saber se o classificador é bom?

### Accuracy — a mais simples

```
accuracy = acertos / total
```

Ótima para começar, mas tem uma **armadilha clássica**: classes desbalanceadas.
Se 99% dos e-mails não são spam, um "modelo" que responde sempre "não é spam"
tem 99% de accuracy — e é inútil.

### Precision e recall — o desempate

Para a classe positiva (ex.: "é fraude"):

- **Precision**: das vezes que o modelo GRITOU "fraude", quantas eram mesmo?
  (mede alarme falso)
- **Recall**: das fraudes que EXISTIAM, quantas o modelo pegou?
  (mede o que escapou)

Há um cabo de guerra entre as duas: um modelo paranóico tem recall alto e
precision baixa; um modelo conservador, o contrário. O **F1-score** é a média
(harmônica) das duas quando você quer um número só.

| Situação | O que priorizar |
|----------|-----------------|
| Filtro de spam | Precision (não pode engolir e-mail importante) |
| Detectar câncer em exame | Recall (não pode deixar passar um caso) |

## Pratique

```bash
python3 5_classificacao.py
```

O script treina a logistic regression do zero com numpy e imprime accuracy,
precision e recall — incluindo a armadilha do dataset desbalanceado.
