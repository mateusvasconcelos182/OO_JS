# Aula 3 — EC2 e as instâncias GPU da AWS

## EC2 em 30 segundos

**EC2 (Elastic Compute Cloud)** = máquinas virtuais por hora. Cada configuração
de máquina é um **instance type** com nome no formato:

```
g4dn.xlarge
│ │   └── tamanho (xlarge, 2xlarge... = mais CPU/RAM/GPUs)
│ └────── variação da geração (d = com SSD local, n = rede melhor)
└──────── família (g = GPU para uso geral)
```

O SageMaker roda EC2 por baixo (com prefixo `ml.`, ex.: `ml.g4dn.xlarge`) —
por isso você precisa conhecer os tipos mesmo sem usar EC2 diretamente.

## As famílias com GPU (as que interessam)

| Família | GPU | VRAM | Perfil |
|---------|-----|------|--------|
| **g4dn** | NVIDIA **T4** | 16 GB | O **melhor custo-benefício para aprender** e para inferência |
| **g5** | NVIDIA A10G | 24 GB | Geração seguinte, treinos médios |
| **g6** | NVIDIA L4 | 24 GB | Mais recente da linha "g" |
| **p3** | NVIDIA V100 | 16 GB | Treino sério (geração 2017, ainda comum) |
| **p4d** | NVIDIA A100 | 40 GB | Treino pesado, multi-GPU |
| **p5** | NVIDIA H100 | 80 GB | O estado da arte — treinar LLMs |

E os chips próprios da Amazon (alternativa ao CUDA, mais baratos, ecossistema
menor): **Trainium** (trn1, treino) e **Inferentia** (inf2, inferência).
Bom saber que existem; o curso fica com NVIDIA/CUDA.

## Preços (us-east-1, on-demand, ordem de grandeza)

| Instância | GPU | ~US$/hora |
|-----------|-----|-----------|
| g4dn.xlarge | 1× T4 | **0,53** |
| g5.xlarge | 1× A10G | 1,01 |
| p3.2xlarge | 1× V100 | 3,06 |
| p4d.24xlarge | 8× A100 | 32,77 |
| p5.48xlarge | 8× H100 | ~98 |

(No SageMaker, os `ml.*` equivalentes custam ~15–40% a mais que o EC2 puro.
Confira sempre o preço atual em [aws.amazon.com/ec2/pricing](https://aws.amazon.com/ec2/pricing/) e
[aws.amazon.com/sagemaker/pricing](https://aws.amazon.com/sagemaker/pricing/).)

A leitura importante: **a g4dn.xlarge a ~US$ 0,50/h é sua amiga.** Um treino de
MNIST leva minutos — centavos. Já uma p4d esquecida ligada no fim de semana =
**US$ 1.500**. É por isso que o billing alert veio antes de tudo.

## Modelos de cobrança

- **On-demand**: paga por segundo/hora, sem compromisso — o default;
- **Spot**: capacidade ociosa com **até 90% de desconto**, MAS a AWS pode tomar
  a máquina de volta com 2 minutos de aviso. Perfeito para treino **com
  checkpoints** (Módulo 4, aula 5 — salvou a cada epoch, retoma de onde parou).
  No SageMaker isso vira o *managed spot training*, que o Módulo 6 usa;
- **Reserved/Savings Plans**: desconto por compromisso de 1–3 anos (empresa).

## Quotas: o pedágio burocrático da primeira vez

⚠️ Conta nova tem **quota ZERO de instâncias GPU** — proteção contra fraude
(mineração de cripto etc.). Antes do Módulo 6 você precisa pedir aumento:

1. Console → **Service Quotas** → AWS services → **Amazon SageMaker**;
2. Procure `ml.g4dn.xlarge for training job usage` → *Request increase* → **1**;
3. Repita para `ml.g4dn.xlarge for endpoint usage` → **1**;
4. Aprovação: de minutos a ~2 dias úteis.

**Faça esse pedido HOJE** — é o único passo do curso com fila de espera.

## O software da máquina GPU

Uma instância GPU crua vem sem nada — driver NVIDIA, CUDA e PyTorch precisam
ser instalados. Na prática ninguém faz isso na mão:

- **EC2**: usa-se uma **Deep Learning AMI** (imagem com tudo pronto);
- **SageMaker**: usa **containers Docker prontos** com PyTorch+CUDA — você nem
  pensa nisso, só diz `framework_version="2.x"`. Mais um motivo para o curso
  usar SageMaker em vez de EC2 puro.

## Exercício (sem gastar nada)

1. Abra a calculadora [calculator.aws](https://calculator.aws) e estime: quanto
   custa treinar 2h/semana numa g4dn.xlarge durante um mês?
2. Peça as quotas (acima) — necessárias para o Módulo 6;
3. Compare na página de preços do SageMaker o `ml.g4dn.xlarge` vs `ml.t3.medium`
   (sem GPU — a que usaremos para notebooks).
