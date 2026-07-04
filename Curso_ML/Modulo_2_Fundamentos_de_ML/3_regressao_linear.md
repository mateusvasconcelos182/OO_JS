# Aula 3 — Regressão linear: seu primeiro modelo

## O problema

Prever o **preço de uma casa** a partir da **área**. Temos um dataset de casas
vendidas (área → preço) e queremos uma função que estime o preço de casas novas.

## O modelo

A regressão linear assume que a relação é uma reta:

```
preço = w * área + b
```

- `w` (**weight**, peso): quanto o preço sobe por m² a mais;
- `b` (**bias**, viés): o valor base quando a área é 0.

Só isso. O modelo tem **2 parâmetros**: `w` e `b`. "Treinar" significa
**encontrar os valores de `w` e `b` que fazem a reta passar o mais perto possível
dos pontos do dataset**.

> Parece simples demais? É de propósito. Uma rede neural (Módulo 3) é
> essencialmente um monte de regressões lineares empilhadas com um tempero
> não-linear. Se você entender `w * x + b` profundamente, entendeu 70% do caminho.

## Como medir se a reta é boa? A loss function

Precisamos de um número que diga "o quão errado" o modelo está.
O padrão para regressão é o **MSE (Mean Squared Error)** — erro quadrático médio:

```
para cada casa:  erro = previsão - preço_real
MSE = média de (erro²)
```

```python
def mse(y_previsto, y_real):
    return ((y_previsto - y_real) ** 2).mean()   # tudo vetorizado com numpy
```

Por que elevar ao quadrado?

1. Erro para cima e para baixo não se cancelam (−5 e +5 não somam zero);
2. Erros grandes são punidos **muito** mais (10² = 100 vs 2² = 4);
3. (O motivo secreto: a função fica *derivável* — importa na próxima aula.)

**Loss baixa = modelo bom.** Treinar = minimizar a loss.

## Tentando na mão

Sem nenhuma técnica, dá para chutar valores de `w` e `b` e ver a loss:

```python
w, b = 1000, 0        # chute: R$ 1000/m²
previsao = w * areas + b
print(mse(previsao, precos))    # loss enorme...

w, b = 3000, 20000    # outro chute
# ... loss menor! estamos "esquentando"
```

O script desta aula faz uma **busca de força bruta**: testa centenas de
combinações de `w` e `b` e fica com a melhor. Funciona aqui porque são só
2 parâmetros — mas uma rede neural moderna tem **bilhões**. Força bruta morre.

Na próxima aula, o algoritmo que resolve isso de verdade — **gradient descent** —
o coração de todo o deep learning.

## Pratique

```bash
python3 3_regressao_linear.py
```
