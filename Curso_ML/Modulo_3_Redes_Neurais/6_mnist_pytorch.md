# Aula 6 — MNIST: um classificador de dígitos de verdade

Chega de XOR. Vamos treinar uma rede que lê **dígitos escritos à mão** — o
"hello world" do deep learning — com um dataset real de 70.000 imagens.

## O dataset MNIST

- 60.000 imagens de treino + 10.000 de teste;
- Cada imagem: 28×28 pixels em tons de cinza (0–255), um dígito de 0 a 9;
- O `torchvision` baixa tudo sozinho na primeira execução (~12 MB).

Cada imagem vira um vetor de 784 números (28×28 "desenrolado") e o label é a
classe certa (0–9). **Classificação multi-classe**: a saída da rede são 10
logits → softmax → probabilidades.

## Novidades desta aula

### 1. DataLoader e mini-batches

Até agora, cada passo de treino usava o dataset **inteiro** (4 amostras...).
Com 60.000 imagens isso é lento e nem cabe na memória em datasets maiores.
A prática universal: **mini-batches** — embaralha os dados e processa em
grupinhos (ex.: 64 imagens por passo).

```python
loader = DataLoader(dataset, batch_size=64, shuffle=True)
for imagens, labels in loader:      # 938 batches por epoch (60000/64)
    ... um passo de treino por batch ...
```

Isso se chama **SGD — stochastic gradient descent**: cada batch dá uma estimativa
"barulhenta" do gradiente, mas você dá 938 passos por epoch em vez de 1.
Na prática converge muito mais rápido. O `batch_size` é mais um hyperparameter —
e no Módulo 4 você verá que **batches maiores são o que mantém a GPU ocupada**.

### 2. CrossEntropyLoss multi-classe

```python
loss_fn = nn.CrossEntropyLoss()   # softmax + cross-entropy numa peça só
```

A rede devolve 10 logits crus; a loss cuida do resto (por isso não há softmax
no `forward`).

### 3. Modo treino vs modo avaliação

```python
modelo.train()    # ativa dropout etc. durante o treino
modelo.eval()     # desliga durante a avaliação
with torch.no_grad():   # e sem gradientes na avaliação (mais rápido, menos memória)
```

## A arquitetura

```
784 pixels → Linear(784, 128) → ReLU → Dropout(0.2) → Linear(128, 10) → 10 logits
```

- **Flatten**: a imagem 28×28 vira um vetor de 784 (a rede densa não sabe que é
  uma imagem — só vê números; redes convolucionais/CNNs, que entendem geometria,
  ficam para seus estudos futuros);
- **Dropout(0.2)**: em cada passo de treino, desliga 20% dos neurônios
  aleatoriamente — a regularização anti-overfitting da aula 6 do Módulo 2, em ação;
- ~101 mil parâmetros. Sua primeira rede de seis dígitos. 

## Expectativa de resultado

Treinando 3 epochs **na CPU** (uns 1–2 minutos):

- Accuracy no teste: **~97%** — de 10.000 dígitos nunca vistos, a rede erra ~300;
- O script mostra a loss caindo batch a batch e imprime alguns erros cometidos
  (alguns são feios até para humanos).

Guarde o tempo de treino que você observar — **no Módulo 4 esse número é a régua
para medir o ganho da GPU.**

## Pratique

```bash
pip install torchvision    # se ainda não tem
python3 6_mnist_pytorch.py
```
