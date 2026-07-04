# Aula 2 — O que é CUDA?

## Definição

**CUDA** (*Compute Unified Device Architecture*) é a plataforma da NVIDIA para
programar GPUs para **computação geral** — não só gráficos. É o que permite
escrever "código que roda nos 5 mil núcleos".

Componentes principais:

- **Driver NVIDIA**: faz o sistema operacional falar com a placa;
- **CUDA Toolkit**: compilador (nvcc), runtime e ferramentas;
- **Bibliotecas otimizadas**: cuBLAS (álgebra linear), **cuDNN** (operações de
  deep learning: convoluções, activations...) — escritas por engenheiros da
  NVIDIA no limite físico do hardware.

CUDA **só funciona em GPU NVIDIA**. É proprietário — e é exatamente esse
ecossistema fechado + 15 anos de vantagem que fazem a NVIDIA dominar o ML.

## A pilha inteira, do seu código ao silício

```
seu código Python           x = x.to("cuda")
        ↓
PyTorch                     traduz operações em chamadas de kernel
        ↓
cuDNN / cuBLAS              implementações ultra-otimizadas
        ↓
CUDA runtime + driver       agenda o trabalho na placa
        ↓
GPU                         milhares de núcleos executando
```

**Você vai trabalhar no andar de cima.** Programar CUDA "na unha" (em C++) é
profissão de especialista de infra de ML; o resto do mundo usa PyTorch e ganha
o desempenho de graça. Mas entender os conceitos abaixo evita que a pilha seja
mágica — e explica os erros que você vai encontrar.

## Conceitos que valem conhecer

### Kernel

Um **kernel** é uma função escrita para rodar **em milhares de threads ao mesmo
tempo**, cada uma cuidando de um pedacinho dos dados:

```c
// pseudo-CUDA: somar dois vetores gigantes
__global__ void somar(float *a, float *b, float *resultado) {
    int i = threadIdx.x + blockIdx.x * blockDim.x;  // "quem sou eu?"
    resultado[i] = a[i] + b[i];                     // cada thread soma UMA posição
}
```

Não tem loop! O "loop" são as 1 milhão de threads, uma por elemento.
Quando o PyTorch faz `a + b` na GPU, um kernel desses dispara por baixo.

### Threads, blocks e grid

As threads são organizadas em **blocks** (grupos que cooperam e compartilham uma
memória rápida), e os blocks formam um **grid**. O hardware distribui os blocks
pelos multiprocessadores da placa (SMs). As threads executam em grupos de 32
(*warps*) que rodam a mesma instrução em passo de marcha — por isso `if/else`
divergente dentro de um warp desperdiça a GPU (metade dos núcleos espera).

### A transferência CPU ↔ GPU (o pedágio)

A GPU tem **memória própria (VRAM)**. Os dados moram na RAM; para a GPU
processá-los, precisam atravessar o barramento PCIe — que é **lento** comparado
à velocidade interna da placa:

```python
x = x.to("cuda")     # RAM -> VRAM: pagou o pedágio
y = modelo(x)        # computa rápido DENTRO da placa
y = y.cpu()          # VRAM -> RAM: pagou de novo
```

Regra de ouro do desempenho: **mande os dados para a GPU e DEIXE-OS lá**.
Ida e volta a cada operação mata o ganho (você vai medir isso na aula 4).

## nvidia-smi: o "gerenciador de tarefas" da GPU

Em qualquer máquina com GPU NVIDIA (incluindo as da AWS):

```
$ nvidia-smi
+-----------------------------------------------------------------------------+
| NVIDIA-SMI 535.x    Driver Version: 535.x    CUDA Version: 12.2             |
|-------------------------------+----------------------+----------------------|
| GPU  Name       Persistence-M | Memory-Usage         | GPU-Util             |
|   0  Tesla T4            On   |  4210MiB / 15360MiB  |    87%               |
+-----------------------------------------------------------------------------+
```

Os dois números que você vai olhar sempre:

- **Memory-Usage**: quanto da VRAM está ocupada (estourou = erro OOM, aula 5);
- **GPU-Util**: % do tempo com a GPU trabalhando. Se estiver baixo durante um
  treino, a GPU está **ociosa esperando dados** — gargalo no carregamento, batch
  pequeno demais... Você está pagando o exército para ficar parado.

## E no PyTorch?

Uma linha para saber se há GPU CUDA disponível:

```python
torch.cuda.is_available()          # True/False
torch.cuda.get_device_name(0)      # "Tesla T4"
```

Próxima aula: usar isso de verdade — o padrão `device` que deixa seu código
rodando em qualquer máquina, com ou sem GPU.
