# Aula 3 — Training job: treinando na GPU da AWS 🚀

Chegou a hora: o MNIST do Módulo 3 treinando numa **NVIDIA T4** na nuvem.

💰 **Custo desta aula**: `ml.g4dn.xlarge` no SageMaker ≈ US$ 0,74/h, cobrada
por segundo **só enquanto o job roda**. Um treino de 5 min ≈ **US$ 0,06**.
(Pré-requisito: a quota aprovada — Módulo 5, aula 3.)

## As duas metades do código

O padrão de todo projeto SageMaker — dois arquivos com papéis diferentes:

| Arquivo | Roda onde | Papel |
|---------|-----------|-------|
| `train.py` | **dentro** do container GPU | o treino em si (PyTorch puro) |
| `3_training_job.py` (launcher) | notebook/sua máquina | configura e dispara o job |

### Metade 1: o train.py

O arquivo [`Projeto_Final/train.py`](../Projeto_Final/train.py) é o MNIST que
você já conhece, com três adaptações para o script mode (aula 1):

```python
# 1. hyperparameters chegam como argumentos de linha de comando
parser.add_argument("--epochs", type=int, default=3)
parser.add_argument("--batch-size", type=int, default=64)

# 2. os caminhos vêm das variáveis de ambiente SM_* (com default local!)
parser.add_argument("--model-dir", default=os.environ.get("SM_MODEL_DIR", "./model"))

# 3. o padrão device do Módulo 4 — na g4dn vira "cuda" sozinho
device = "cuda" if torch.cuda.is_available() else "cpu"
```

E no final, salva o modelo em `--model-dir`. Só. **Teste sempre local primeiro**
(`python3 train.py --epochs 1`) — debugar de graça na sua máquina é melhor que
debugar a US$ 0,74/h.

### Metade 2: o launcher (o Estimator)

```python
from sagemaker.pytorch import PyTorch

estimator = PyTorch(
    entry_point="train.py",              # o script da metade 1
    source_dir=".",                      # pasta enviada para o container
    role=role,                           # a execution role (aula 2)
    instance_type="ml.g4dn.xlarge",      # 🎯 A GPU!
    instance_count=1,
    framework_version="2.5",             # container PyTorch pronto (com CUDA)
    py_version="py311",
    hyperparameters={"epochs": 3, "batch-size": 128},   # vira --epochs 3 ...
)

estimator.fit()                          # dispara e transmite os logs ao vivo
```

## O que acontece quando você roda `fit()`

```
1. SDK zipa o source_dir e sobe para o S3
2. AWS provisiona a ml.g4dn.xlarge (~2-4 min)  ← paga a partir daqui
3. Container PyTorch/CUDA baixa código (e dados de canais S3, se houver)
4. Roda: python train.py --epochs 3 --batch-size 128
5. O que estiver em SM_MODEL_DIR vira model.tar.gz no S3
6. Máquina destruída. Cobrança encerrada. 💚
```

Os logs aparecem no seu notebook em tempo real (e ficam no CloudWatch).
A linha que você quer ver, vinda do nosso train.py:

```
device: cuda (Tesla T4)   ← A GPU EXISTE E É SUA (por alguns minutos)
```

E no final o SDK imprime `Billable seconds: 297` — você pagou ~5 minutos.

## Canais de dados (para datasets de verdade)

O MNIST é baixado pelo torchvision dentro do job (simples para aprender).
Com dataset próprio, o jeito certo é passar canais S3 ao `fit()`:

```python
estimator.fit({"training": "s3://meu-bucket/dataset/"})
# dentro do container, os arquivos aparecem em SM_CHANNEL_TRAINING
```

## Spot training: o mesmo treino com desconto

Lembra das spot instances (Módulo 5)? No SageMaker é ligar três parâmetros:

```python
use_spot_instances=True,
max_run=1800,                  # limite de duração (segundos)
max_wait=3600,                 # quanto esperar por capacidade spot
```

Desconto típico de 60–70%; o SDK reporta `Managed Spot Training savings: 70%`.
Para jobs curtos como o nosso, é de graça quase.

## Se der errado (e a primeira vez sempre dá algo)

- **`ResourceLimitExceeded`**: a quota (Módulo 5, aula 3) não está aprovada;
- **Erro de import/sintaxe nos logs**: você não testou local antes 😉;
- **Job "Failed"**: a exceção completa do Python está no final do log do
  CloudWatch — leia do fim para o começo;
- Cancelar um job rodando: console → Training jobs → Stop (para a cobrança).

## Pratique

O launcher completo e comentado está em
[`Projeto_Final/launch_training.py`](../Projeto_Final/launch_training.py).
Rode do notebook (célula a célula) ou da sua máquina com `aws configure` feito.
Depois confira no S3: `.../output/model.tar.gz` — **seu primeiro modelo treinado
em GPU na nuvem.** Próxima aula: colocá-lo no ar.
