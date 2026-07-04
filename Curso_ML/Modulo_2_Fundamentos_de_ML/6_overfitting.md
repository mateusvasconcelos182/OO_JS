# Aula 6 — Overfitting, underfitting e validação

O inimigo nº 1 de quem treina modelos não é loss alta — é o modelo que **parece
ótimo no treino e falha no mundo real**.

## Decorar vs aprender

Volte à analogia do aluno (Aula 2):

- **Aprender** = entender o padrão → resolve questões novas;
- **Decorar** = memorizar o gabarito → só acerta as questões que já viu.

Modelos fazem exatamente isso:

| | Loss no TREINO | Loss no TESTE | Diagnóstico |
|---|---|---|---|
| **Underfitting** | alta | alta | Modelo simples demais — não aprendeu nem o treino |
| **Bom** | baixa | baixa (parecida) | Generalizou 🎉 |
| **Overfitting** | baixíssima | alta | Decorou o treino, inclusive o **ruído** |

## Como acontece o overfitting?

Um modelo com **capacidade demais para poucos dados** tem espaço para memorizar.

Exemplo clássico: 10 pontos que seguem mais ou menos uma reta.

- Ajustar uma **reta** (2 parâmetros): erra um pouquinho em cada ponto, mas captura
  a tendência → generaliza;
- Ajustar um **polinômio de grau 9** (10 parâmetros): passa **exatamente** em cima
  de todos os pontos (loss de treino = 0!), fazendo curvas malucas entre eles →
  qualquer ponto novo cai longe da curva.

O polinômio não aprendeu o padrão; decorou os pontos **incluindo o ruído deles**.

Redes neurais modernas têm milhões/bilhões de parâmetros — capacidade de sobra
para decorar qualquer coisa. Por isso este assunto é tão central.

## Como detectar: o validation set

Split completo de um projeto real:

```
dataset → [ treino 70% | validation 15% | teste 15% ]
```

- **Treino**: o modelo aprende;
- **Validation (val)**: você monitora **durante** o desenvolvimento — compara
  arquiteturas, ajusta learning rate, decide quando parar;
- **Teste**: usado **UMA vez, no final**. Se você ajustar o modelo olhando para o
  teste, ele vira um segundo validation e você perde a medida honesta.

O sinal clássico de overfitting durante o treino:

```
loss de treino:     ↘ ↘ ↘ ↘ ↘  (continua caindo)
loss de validation: ↘ ↘ ↘ ↗ ↗  (cai... e começa a SUBIR)
                            ↑ overfitting começou aqui — pare o treino!
```

## Como combater (o arsenal)

1. **Mais dados** — o remédio mais eficaz; fica difícil decorar 1 milhão de exemplos;
2. **Early stopping** — parar o treino quando a loss de validation começa a subir;
3. **Modelo menor** — menos parâmetros, menos capacidade de decorar;
4. **Regularização (L2 / weight decay)** — penaliza pesos grandes na loss,
   forçando soluções mais "suaves";
5. **Dropout** (específico de redes neurais, Módulo 3) — a cada passo de treino,
   desliga aleatoriamente uma fração dos neurônios; a rede não pode depender
   demais de nenhum caminho específico;
6. **Data augmentation** (imagens) — gira/espelha/recorta as imagens de treino,
   multiplicando os dados de graça.

Não precisa decorar todos agora — você vai usar early stopping e dropout na
prática no Módulo 3.

## Checkpoint do módulo

Você agora sabe o que é: dataset, feature, label, train/val/test split,
normalização, modelo, parâmetro vs hyperparameter, loss (MSE, cross-entropy),
gradient descent, learning rate, epoch, training loop, accuracy/precision/recall,
overfitting/underfitting e regularização.

**Isso é o vocabulário completo de fundamentos.** Próximo módulo: redes neurais —
onde tudo isso se junta.
