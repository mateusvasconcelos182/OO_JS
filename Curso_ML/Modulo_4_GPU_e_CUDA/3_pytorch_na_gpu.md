# Aula 3 — PyTorch na GPU: o padrão `device`

## A regra do jogo

Para uma operação rodar na GPU, **todos os tensores envolvidos precisam estar
na GPU**. Misturar dá o erro mais famoso do PyTorch:

```
RuntimeError: Expected all tensors to be on the same device,
but found at least two devices, cuda:0 and cpu!
```

Quando você vir isso (e você VAI ver), significa: esqueceu de mandar o modelo
ou os dados para a GPU.

## O padrão universal: detectar o device uma vez

Todo script PyTorch profissional começa assim:

```python
device = "cuda" if torch.cuda.is_available() else "cpu"
```

E daí em diante, **tudo** vai para esse device:

```python
modelo = MinhaRede().to(device)         # move TODOS os pesos do modelo

for imagens, labels in loader:
    imagens = imagens.to(device)        # move o batch
    labels = labels.to(device)
    logits = modelo(imagens)            # roda inteiro na GPU
    ...
```

O código fica **portável**: na sua máquina sem GPU roda em CPU; numa instância
da AWS com GPU, acelera sozinho — sem mudar uma linha. É exatamente assim que o
`train.py` do SageMaker (Módulo 6) será escrito.

> Num Mac com chip M1/M2/M3, troque `"cuda"` por `"mps"` e a GPU da Apple entra
> no jogo. O padrão é o mesmo.

## Detalhes que importam

### `.to(device)` copia (para tensores)

```python
x_gpu = x.to("cuda")     # x continua na CPU; x_gpu é uma CÓPIA na VRAM
```

Em modelos (`nn.Module`), `.to()` move os pesos "in place". Em tensores, devolve
uma cópia — atenção para usar o valor retornado.

### Criar direto na GPU é mais rápido que criar e mover

```python
ruido = torch.randn(1000, 1000, device=device)   # nasce na VRAM, sem pedágio
```

### Trazer de volta para a CPU

`print`, numpy e matplotlib vivem na CPU. Para inspecionar resultados:

```python
loss.item()              # escalar: já devolve um float do Python
tensor.cpu().numpy()     # array: traz para a RAM e converte
```

### GPU é assíncrona (pegadinha de benchmark)

Quando você chama `y = x @ x` na GPU, o Python **não espera** a conta terminar —
ele enfileira o trabalho e segue. Para medir tempo corretamente:

```python
torch.cuda.synchronize()     # espera a fila da GPU esvaziar
inicio = time.perf_counter()
y = x @ x
torch.cuda.synchronize()     # espera de novo antes de olhar o relógio
tempo = time.perf_counter() - inicio
```

Sem o `synchronize()`, você mede o tempo de *enfileirar* (microssegundos) e
conclui que a GPU é infinitamente rápida. 

### Salvando modelos treinados na GPU

```python
torch.save(modelo.state_dict(), "modelo.pt")            # salvar (pesos apenas)
modelo.load_state_dict(torch.load("modelo.pt", map_location=device))
```

O `map_location` permite carregar em CPU um modelo treinado em GPU — essencial
quando você treina na nuvem e roda a inferência em outro lugar.

## Pratique

```bash
python3 3_pytorch_na_gpu.py
```

O script funciona **em qualquer máquina**: detecta o device, mostra o padrão em
ação e, se houver GPU, exibe nome e memória. Sem GPU ele roda em CPU e te avisa —
guarde-o para rodar de novo dentro do SageMaker no Módulo 6!
