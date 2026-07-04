# Aula 1 — O que é o SageMaker?

## O problema que ele resolve

Você já sabe treinar uma rede em PyTorch. Para fazer isso na nuvem "na mão"
(EC2 puro), você teria que: subir a máquina GPU, instalar driver/CUDA/PyTorch,
copiar código e dados, treinar, copiar o modelo para fora, **lembrar de desligar
tudo**, e depois montar um servidor de inferência você mesmo...

**Amazon SageMaker** é a plataforma de ML da AWS que empacota esse ciclo:

```
preparar dados → treinar → avaliar → deploy → monitorar
```

Cada etapa vira um serviço gerenciado. Você escreve o `train.py`; a
infraestrutura (máquinas, containers, rede, logs) é problema deles.

## As peças que o curso usa

### 1. Notebooks (aula 2)

Um Jupyter na nuvem — o seu "posto de comando". Roda numa maquininha barata
**sem GPU** (`ml.t3.medium`, ~US$ 0,05/h); dela você dispara os trabalhos
pesados. **A GPU não fica no notebook** — esse é o segredo da economia.

### 2. Training Jobs (aula 3) — o coração do SageMaker

Você diz: "rode ESTE script, NESTA instância GPU, com os dados DESTE bucket":

```
job criado → AWS sobe uma ml.g4dn.xlarge → container PyTorch+CUDA pronto
→ baixa os dados do S3 → roda seu train.py → salva o modelo no S3
→ A MÁQUINA MORRE SOZINHA 💚
```

A última linha é a beleza da coisa: **impossível esquecer ligado**. Você paga
pelos segundos de treino, e o modelo fica no S3.

### 3. Endpoints (aula 4)

Deploy do modelo treinado: o SageMaker sobe uma máquina com seu modelo atrás de
uma API HTTPS — sua aplicação (Node, por exemplo 😉) chama e recebe previsões.
⚠️ Endpoint é o **oposto** do training job: fica ligado (cobrando) **até você
deletar**.

### 4. O resto do ecossistema (só para reconhecer os nomes)

**Studio** (o IDE web que engloba tudo), **JumpStart** (modelos prontos,
inclusive LLMs), **Pipelines** (automação/MLOps), **Ground Truth** (rotulagem),
**Data Wrangler** (preparação de dados), **Feature Store**, **Model Monitor**...
Não se assuste com o catálogo: o núcleo é o que está acima.

## Os 3 conceitos técnicos para a aula 3

### Execution Role

A **IAM role** que o SageMaker assume para trabalhar em seu nome (ler o dataset
no S3, escrever logs...). Criada uma vez, usada em tudo (aula 2 mostra como).

### Containers prontos

Todo training job roda dentro de um **container Docker**. A AWS mantém imagens
prontas de PyTorch com CUDA configurado — você só escolhe a versão
(`framework_version="2.5"`). Nada de instalar driver.

### Script mode

Seu `train.py` roda **igualzinho** local e na nuvem, graças a um contrato de
variáveis de ambiente que o SageMaker injeta no container:

| Variável | Significado |
|----------|-------------|
| `SM_MODEL_DIR` | Pasta onde salvar o modelo (vai automática para o S3) |
| `SM_CHANNEL_TRAINING` | Pasta onde os dados do S3 foram montados |

O script lê essas variáveis com um default local:

```python
parser.add_argument("--model-dir", default=os.environ.get("SM_MODEL_DIR", "./model"))
```

→ na sua máquina salva em `./model`; no SageMaker, no S3. Mesmo arquivo.

## O SDK em Python

Interagimos com o SageMaker pelo **SageMaker Python SDK** (`pip install sagemaker`),
bem mais amigável que o boto3 cru:

```python
from sagemaker.pytorch import PyTorch

estimator = PyTorch(
    entry_point="train.py",              # seu script
    instance_type="ml.g4dn.xlarge",      # a GPU (Módulo 5, aula 3!)
    instance_count=1,
    framework_version="2.5",             # container PyTorch pronto
    ...
)
estimator.fit("s3://meu-bucket/dados")   # roda o ciclo inteiro
```

É esse código que você escreve na aula 3. Antes, o posto de comando: aula 2 —
criar o notebook.
