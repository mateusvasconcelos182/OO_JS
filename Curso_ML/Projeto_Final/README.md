# Projeto Final — MNIST do zero ao endpoint, com GPU no SageMaker

Tudo que o curso ensinou, num fluxo só:

```
train.py local (CPU, grátis)  →  training job na ml.g4dn.xlarge (GPU)
     →  model.tar.gz no S3  →  endpoint de inferência  →  previsões via API
     →  DELETE de tudo
```

💰 **Custo total do projeto seguindo o roteiro: menos de US$ 1.**

## Os arquivos

| Arquivo | Roda onde | O que faz |
|---------|-----------|-----------|
| [`train.py`](train.py) | sua máquina E dentro do container GPU | treina o classificador MNIST (script mode) |
| [`inference.py`](inference.py) | dentro do container do endpoint | como carregar o modelo e prever |
| [`launch_training.py`](launch_training.py) | notebook SageMaker (ou sua máquina) | dispara o training job na GPU |
| [`deploy_and_test.py`](deploy_and_test.py) | notebook SageMaker (ou sua máquina) | deploy, teste real e **delete** do endpoint |

## Roteiro

### Etapa 0 — Pré-requisitos

- Módulos 5 e 6 feitos: conta, budget, `aws configure` (se rodar da sua máquina),
  quota de `ml.g4dn.xlarge` aprovada (training E endpoint);
- `pip install sagemaker` onde for rodar os launchers (o notebook já tem).

### Etapa 1 — Treine LOCAL primeiro (grátis e obrigatório)

```bash
python3 train.py --epochs 1
```

Deve imprimir `device: cpu`, treinar 1 epoch (~1 min), mostrar accuracy ~95% e
salvar `./model/model.pt`. **Se não funciona local, não suba para a nuvem** —
debugar na AWS custa por minuto.

### Etapa 2 — Training job na GPU

```bash
python3 launch_training.py
```

Acompanhe os logs: procure a linha `device: cuda (Tesla T4)` 🎉 e, no final,
`Billable seconds`. Anote o tempo por epoch e compare com a sua CPU
(a régua do Módulo 4!).

### Etapa 3 — Deploy + teste + DELETE (uma sessão só!)

```bash
python3 deploy_and_test.py
```

O script sobe o endpoint, manda dígitos reais do MNIST, imprime previsão vs
gabarito e **pergunta se pode deletar o endpoint. Responda sim.**
Depois confirme no console: Endpoints = lista vazia.

### Etapa 4 — Cleanup final

Checklist do [Módulo 6, aula 5](../Modulo_6_SageMaker/5_cleanup_e_custos.md).

## Ideias para ir além

1. **Fashion-MNIST**: troque `datasets.MNIST` por `datasets.FashionMNIST` no
   train.py (roupas em vez de dígitos — mesmo formato, problema mais difícil);
2. **Spot training**: ative no `launch_training.py` (o código está lá,
   comentado) e compare o custo;
3. **Serverless inference**: mude o deploy (Módulo 6, aula 4) e tenha um
   endpoint que custa zero parado;
4. **Chame da sua app JS**: `@aws-sdk/client-sagemaker-runtime` no npm —
   una os dois mundos deste repositório;
5. **Suba um nível de modelo**: uma CNN (`nn.Conv2d`) no lugar das camadas
   `Linear` passa de 99% no MNIST. Pesquise "PyTorch CNN MNIST" — você já tem
   base para entender tudo que vai encontrar.

## O que você construiu

Um pipeline de ML **profissional de verdade**: código testado localmente,
treino efêmero em GPU na nuvem, artefato versionado no S3, deploy gerenciado e
desmontagem limpa. É o mesmo esqueleto usado em produção por aí — só muda o
tamanho do modelo e dos dados. 🎓
