# Aula 2 — Dados: features, labels, train/test split e normalização

## Tudo vira número

Modelos só entendem números. O primeiro trabalho é transformar o mundo em arrays:

- **Casa**: `[área_m2, quartos, banheiros, idade]` → `[120, 3, 2, 15]`
- **Imagem 28×28 em tons de cinza**: 784 números (um por pixel, 0–255)
- **Texto**: cada palavra vira um número ou vetor (tokenização — mundo dos LLMs)
- **Categoria** ("bairro A/B/C"): vira colunas 0/1 (*one-hot encoding*):
  bairro B → `[0, 1, 0]`

No fim, o dataset é sempre uma matriz:

```python
# X: uma LINHA por exemplo, uma COLUNA por feature  → shape (n_exemplos, n_features)
X = np.array([
    [120, 3, 2, 15],     # casa 1
    [80,  2, 1, 5],      # casa 2
    [200, 4, 3, 30],     # casa 3
])
# y: um label por exemplo → shape (n_exemplos,)
y = np.array([500_000, 350_000, 900_000])   # preços
```

## Train/test split — a regra mais importante do ML

**Nunca avalie o modelo nos mesmos dados em que ele treinou.**

Analogia: se o professor entrega a prova com gabarito para estudar e depois aplica
**a mesma prova**, a nota 10 não prova que o aluno aprendeu — só que decorou.

Por isso separamos:

- **Treino (train)** ~80%: o modelo aprende aqui;
- **Teste (test)** ~20%: fica **trancado num cofre** até o fim; mede se o modelo
  funciona em dados que nunca viu (isso se chama **generalização**).

```python
# embaralhar antes de cortar (e sempre embaralhar X e y JUNTOS!)
indices = np.random.permutation(len(X))
X, y = X[indices], y[indices]

corte = int(0.8 * len(X))
X_train, X_test = X[:corte], X[corte:]    # slicing da Aula 2 do Módulo 1!
y_train, y_test = y[:corte], y[corte:]
```

Em projetos reais existe ainda um terceiro pedaço, o **validation set**, usado
para ajustar configurações durante o desenvolvimento — falamos dele na aula 6.

## Normalização — colocando as features na mesma escala

Olhe as features da casa: área vai de 50 a 400, quartos de 1 a 5. Se deixar assim,
a área "grita mais alto" só por ser um número maior, e o treino fica instável.

Solução: **normalizar** (padronizar) cada feature. A forma mais comum
(*standardization* / z-score):

```python
media = X_train.mean(axis=0)     # média de cada coluna
desvio = X_train.std(axis=0)     # desvio-padrão de cada coluna

X_train_norm = (X_train - media) / desvio    # broadcasting do numpy!
X_test_norm = (X_test - media) / desvio      # ATENÇÃO: usa média/desvio DO TREINO
```

Depois disso, cada feature tem média ~0 e desvio ~1 — todas na mesma escala.

> **Pegadinha clássica**: a média e o desvio são calculados **só no treino** e
> reaproveitados no teste. Se você calcular usando o dataset inteiro, informação
> do teste "vaza" para o treino (*data leakage*) e sua avaliação vira mentira.

Para imagens, a normalização usual é simplesmente dividir por 255:
pixels 0–255 viram 0–1.

## Recapitulando o vocabulário

```
dataset  →  matriz X (n_exemplos, n_features)  +  vetor y (n_exemplos,)
         →  embaralha  →  corta em train/test  →  normaliza (com stats do treino)
```

Na próxima aula, finalmente: **treinar o primeiro modelo** — regressão linear.
