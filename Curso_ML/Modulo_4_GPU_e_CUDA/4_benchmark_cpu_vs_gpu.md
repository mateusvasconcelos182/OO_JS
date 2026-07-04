# Aula 4 — Benchmark: medindo CPU vs GPU de verdade

Chega de promessas de "10× a 100×" — vamos **medir**. O script desta aula roda
dois experimentos e imprime uma tabela de tempos.

## Experimento 1: multiplicação de matrizes pura

Multiplicamos matrizes de tamanhos crescentes (256×256 até 8192×8192) na CPU e
na GPU. O que você deve observar (rodando numa máquina com GPU):

| Tamanho | O que acontece |
|---------|----------------|
| Pequeno (256) | GPU **empata ou perde** — o custo fixo de disparar o kernel domina |
| Médio (2048) | GPU dispara na frente: 10–30× |
| Grande (8192) | 50–100×+ — o exército de núcleos totalmente ocupado |

Lição: **GPU brilha com trabalho grande**. É a mesma lição do numpy vs loop,
um andar acima.

## Experimento 2: o pedágio da transferência

O mesmo cálculo, de dois jeitos:

1. **Dados já na GPU** → só computa;
2. **Dados na CPU** → copia para a GPU, computa, copia de volta — **a cada rodada**.

O jeito 2 pode ser mais lento que a CPU pura para operações leves! É a prova
prática da regra de ouro da aula 2: *mande os dados para a GPU e deixe-os lá*.

No treino real, isso vira a prática de: carregar o batch → `to(device)` →
**todos os passos de forward/backward/update acontecem na VRAM** → só métricas
(`loss.item()`) voltam para a CPU.

## Como medir tempo na GPU sem se enganar

Relembrando a pegadinha da aula 3 — a GPU é assíncrona:

```python
torch.cuda.synchronize()      # zera a fila antes de começar a cronometrar
t0 = time.perf_counter()
... trabalho ...
torch.cuda.synchronize()      # espera terminar antes de parar o cronômetro
tempo = time.perf_counter() - t0
```

O script também faz um **warm-up** (uma rodada descartada) antes de medir:
a primeira chamada CUDA carrega kernels e aloca memória, e distorceria a medição.
Essas duas práticas (sync + warm-up) são o padrão de qualquer benchmark sério.

## Onde rodar se você não tem GPU NVIDIA

- **Google Colab** (grátis): colab.research.google.com → Runtime → Change
  runtime type → **T4 GPU**. Cole o script e rode;
- **Kaggle Notebooks** (grátis): 30h/semana de GPU;
- **SageMaker** (Módulo 6): você vai rodar exatamente este script lá como
  primeiro teste da instância GPU. 

Sem GPU, o script roda só a parte de CPU e imprime os tempos dela — já vale para
sentir como o tempo **explode com o tamanho** (matmul cresce com n³!).

## Pratique

```bash
python3 4_benchmark_cpu_vs_gpu.py
```

Anote os números que você obtiver. Números > fé.
