# Aula 1 — Por que GPU? CPU vs GPU

## Dois tipos de trabalhador

**CPU** (o processador comum): poucos núcleos (4–32), cada um **extremamente
inteligente e rápido** — ótimo para tarefas sequenciais e cheias de decisões
(`if`s, chamadas de API, lógica de negócio). É um time pequeno de engenheiros
seniores.

**GPU** (placa de vídeo): **milhares** de núcleos (uma NVIDIA T4 tem 2.560;
uma A100 tem 6.912), cada um individualmente simples e "burro" — mas todos
trabalhando **ao mesmo tempo**. É um exército de 5 mil estagiários que só sabem
fazer conta de multiplicar. 

Para rodar um site? Os engenheiros ganham fácil.
Para multiplicar 10 milhões de números... o exército de estagiários **massacra**.

## Por que ML é o caso perfeito para GPU

Lembre do que é uma rede neural por dentro (Módulo 3, aula 3):

```
camada = X @ W + b     ← multiplicação de matrizes
```

Treinar uma rede = fazer **bilhões de multiplicações de matrizes** (forward e
backward, batch após batch, epoch após epoch).

E a multiplicação de matrizes tem uma propriedade de ouro: **cada célula do
resultado é independente das outras**. A célula (0,0) não precisa esperar a
(0,1) — podem ser calculadas TODAS ao mesmo tempo, uma por núcleo.

Esse tipo de problema tem nome: **embaraçosamente paralelo** (*embarrassingly
parallel*). É a especialidade exata da GPU.

> Você já viu essa história em miniatura: no Módulo 1, o numpy vetorizado foi
> ~50× mais rápido que o loop Python. A GPU é o próximo degrau da MESMA escada:
> loop Python → numpy (C na CPU) → GPU (milhares de núcleos).

## De onde vêm as GPUs? Dos jogos!

GPU = *Graphics Processing Unit*. Renderizar um jogo = calcular a cor de milhões
de pixels por frame, todos independentes — o mesmo perfil de problema.
Nos anos 2000, pesquisadores perceberam que "calcular pixels" e "multiplicar
matrizes" são a mesma ginástica, e começaram a usar placas de jogo para ciência.
A NVIDIA abraçou isso e criou o CUDA (próxima aula) — e hoje o ML é um negócio
maior para ela que os jogos.

## Os números que importam

| | CPU típica | GPU (NVIDIA T4) | GPU (A100) |
|---|---|---|---|
| Núcleos | 8–32 | 2.560 | 6.912 |
| Paralelismo | dezenas de threads | dezenas de MILHARES | idem |
| TFLOPS (float32) | ~1 | 8 | 19,5 |
| Memória dedicada | usa a RAM | 16 GB VRAM | 40/80 GB VRAM |

TFLOPS = trilhões de operações de ponto flutuante por segundo.
Em treino de rede real, o ganho típico é de **10× a 100×**: um treino de uma
semana na CPU cai para algumas horas na GPU.

## Quando a GPU NÃO ajuda

- Tarefas sequenciais (cada passo depende do anterior) sem paralelismo;
- Modelos/dados minúsculos: "contratar o exército" tem custo fixo — copiar dados
  para a GPU leva tempo, e um XOR de 4 amostras roda mais rápido na CPU (você vai
  MEDIR isso na aula 4);
- Código cheio de `if`/`else` divergentes — os núcleos da GPU trabalham em
  grupos que executam a mesma instrução juntos (aula 2).

## O panorama do hardware

- **NVIDIA**: domina o ML (por causa do CUDA — próxima aula);
- **AMD**: forte em jogos; em ML existe (ROCm), mas o ecossistema é bem menor;
- **Google TPU**: chip próprio do Google para redes neurais (só na nuvem deles);
- **AWS Trainium/Inferentia**: chips próprios da Amazon (aparecem no Módulo 5);
- **Apple Silicon (M1/M2/M3...)**: PyTorch roda na GPU do Mac via "mps" — dá para
  brincar localmente se você tem um Mac.

Próxima aula: o que exatamente é CUDA — a peça de software que transformou a
NVIDIA na empresa mais valiosa do mundo.
