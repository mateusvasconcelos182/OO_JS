# Aula 2 — Criando seu ambiente: Notebook Instance passo a passo

💰 **Custo desta aula**: `ml.t3.medium` ≈ US$ 0,05/h ligada. Alguns centavos,
DESDE que você **pare a instância ao terminar** (último passo, não pule).

## Studio vs Notebook Instance

A AWS oferece dois caminhos para ter um Jupyter gerenciado:

- **SageMaker Studio**: o IDE web completo (a aposta atual da AWS) — mais
  recursos, mas mais conceitos (domains, users, spaces...);
- **Notebook Instance**: o jeito clássico e direto — uma máquina, um Jupyter.

**O curso usa Notebook Instance** por ser mais simples de criar e — importante —
**mais simples de desligar por completo**. Tudo que fazemos funciona igual no
Studio quando você quiser migrar.

## Passo a passo

### 1. Criar a notebook instance

1. Console (região `us-east-1`!) → **Amazon SageMaker** → *Notebooks* →
   **Create notebook instance**;
2. **Name**: `curso-ml`;
3. **Instance type**: `ml.t3.medium` (SEM GPU — o treino pesado não roda aqui!);
4. **Platform identifier / volume**: defaults estão ok (5 GB bastam).

### 2. A execution role (momento importante)

Em **Permissions and encryption** → IAM role → **Create a new role**:

- "S3 buckets you specify": pode marcar **Any S3 bucket** (conta de estudos);
- A AWS cria uma role `AmazonSageMaker-ExecutionRole-...`.

Essa é a **execution role** da aula 1 — os notebooks E os training jobs vão
usá-la para acessar o S3. Guarde o nome dela.

### 3. Criar e abrir

*Create notebook instance* → status `Pending` → `InService` (~3 min) →
**Open JupyterLab**.

### 4. Test-drive

Novo notebook com kernel **conda_pytorch** (PyTorch já instalado!) e rode:

```python
import torch, sagemaker, boto3

print(torch.__version__)
print(torch.cuda.is_available())     # False! t3.medium não tem GPU — e está certo

sessao = sagemaker.Session()
print(sessao.default_bucket())       # um bucket que o SageMaker cria para você

from sagemaker import get_execution_role
print(get_execution_role())          # a ARN da sua execution role
```

Repare no `default_bucket`: o SageMaker cria um bucket
`sagemaker-us-east-1-SUACONTA` — pode usá-lo em vez do seu (Módulo 5, aula 2),
tanto faz.

Dica: o terminal do JupyterLab (*File → New → Terminal*) é um Linux completo —
`git clone` no seu repositório e você tem este curso dentro do notebook.

### 5. ⚠️ PARAR ao terminar (o hábito)

**Notebooks → selecione `curso-ml` → Actions → Stop.**

- `Stopped` = **não cobra computação** (só uns centavos do disco). Seus arquivos
  ficam salvos; amanhã é só *Start*;
- Esquecer `InService` = ~US$ 1,20/dia pingando à toa.

## O fluxo de trabalho do resto do curso

```
[sua máquina]              [notebook ml.t3.medium]           [ml.g4dn.xlarge GPU]
 escreve o código  ──git──▶  dispara o training job  ──────▶  treina e morre
                                    │                              │
                                    ▼                              ▼
                              acompanha logs                 modelo no S3
```

O notebook é barato e fica ligado só durante a sessão; a GPU cara vive **minutos**.
Este desenho é o jeito profissional — e econômico — de usar a nuvem.

Próxima aula: o training job com GPU. O momento que o curso inteiro preparou.
