# Aula 1 — O que é Machine Learning?

## Programação tradicional vs Machine Learning

Toda a sua vida de programador até aqui foi assim:

```
REGRAS + DADOS  →  [seu programa]  →  RESPOSTAS
```

Você escreve as regras (`if desconto > 10: ...`) e o programa aplica.

Machine Learning inverte o jogo:

```
DADOS + RESPOSTAS  →  [algoritmo de ML]  →  REGRAS (o "modelo")
```

Você mostra **exemplos com a resposta certa** e o algoritmo **descobre as regras
sozinho**. Essas regras descobertas são chamadas de **modelo**.

### Por que alguém faria isso?

Porque tem problema que ninguém consegue escrever as regras na mão. Tente escrever
um `if/else` que reconhece um gato numa foto:

```python
if pixel[3][7] > 200 and orelha_pontuda and ...:   # boa sorte 😅
```

Impossível. Mas mostre 100 mil fotos rotuladas ("gato" / "não gato") para um
algoritmo de ML e ele **aprende** os padrões que separam uma coisa da outra.

## Vocabulário essencial (memorize — aparece em tudo)

| Termo | O que é | Exemplo (prever preço de casa) |
|-------|---------|-------------------------------|
| **dataset** | O conjunto de exemplos | 10.000 casas vendidas |
| **feature** (X) | Uma característica de entrada | área, nº de quartos, bairro |
| **label** / **target** (y) | A resposta certa | o preço que a casa vendeu |
| **modelo** | A "regra aprendida" | a função que estima o preço |
| **treinar** (train/fit) | Ajustar o modelo aos dados | mostrar as 10.000 casas |
| **inferência** (inference/predict) | Usar o modelo treinado | estimar o preço de uma casa nova |
| **parâmetros** / **pesos** (weights) | Os números internos que o treino ajusta | os coeficientes da função |

Convenção universal: `X` = features (entrada), `y` = labels (saída esperada).

## Os 3 tipos de Machine Learning

### 1. Supervised learning (aprendizado supervisionado) — o foco deste curso

Você tem exemplos **com a resposta certa** (labels). Dois sub-tipos:

- **Regressão**: prever um **número** — preço de casa, temperatura amanhã;
- **Classificação**: prever uma **categoria** — spam ou não, qual dígito (0–9)
  está na imagem, gato/cachorro.

### 2. Unsupervised learning (não supervisionado)

Só dados, **sem resposta certa**. O algoritmo procura estrutura sozinho —
ex.: agrupar clientes parecidos (clustering), detectar transações anômalas.

### 3. Reinforcement learning (por reforço)

Um **agente** age num ambiente e recebe **recompensas/punições**, aprendendo por
tentativa e erro — robôs, jogos (o AlphaGo), carros autônomos.

## Onde entram redes neurais, deep learning e GPU?

```
Inteligência Artificial (o campo todo)
└── Machine Learning (aprender com dados)
    └── Redes Neurais (um tipo de modelo, inspirado no cérebro)
        └── Deep Learning (redes neurais GRANDES, com muitas camadas)
```

- **Rede neural** = um tipo específico de modelo (Módulo 3);
- **Deep learning** = redes com muitas camadas ("deep" = profundas) — dominam
  imagem, áudio, texto (o ChatGPT é deep learning);
- **GPU** = o hardware que torna viável treinar essas redes: o treino é quase todo
  multiplicação de matrizes gigantes, e GPU faz isso milhares de vezes em paralelo
  (Módulo 4);
- **SageMaker** = o serviço da AWS que aluga essas GPUs e organiza o processo de
  treino e deploy (Módulo 6).

## O fluxo de trabalho de todo projeto de ML

1. **Coletar dados** e limpar (a parte mais demorada da vida real!);
2. **Separar** em treino e teste (aula 2);
3. **Escolher e treinar** um modelo (aulas 3–5);
4. **Avaliar** no conjunto de teste (aula 5 e 6);
5. **Fazer deploy** — colocar o modelo para responder requisições (Módulo 6);
6. **Monitorar** e re-treinar quando o mundo mudar.

Na próxima aula: como os dados viram números e por que dividimos treino/teste.
