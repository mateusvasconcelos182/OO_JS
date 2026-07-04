# Aula 4 — Deploy: seu modelo virando uma API

O `model.tar.gz` no S3 não serve a ninguém parado lá. **Deploy** = colocar o
modelo atrás de uma API HTTPS que qualquer aplicação pode chamar. No SageMaker,
isso é um **endpoint**.

💰 **ATENÇÃO — esta é a aula mais perigosa do curso**: endpoint cobra **por hora
ligado, para sempre, até você deletar**. Faça a aula inteira numa sessão só e
**delete o endpoint no final**. Custo fazendo assim: ~US$ 0,50.

## Real-time endpoint

```
sua aplicação ──HTTPS──▶ endpoint (máquina com o modelo) ──▶ previsão
```

O SageMaker sobe a instância, carrega o modelo no container de inferência e
mantém tudo no ar 24/7, com auto-scaling e monitoramento se você quiser.

## Deploy em uma linha (a partir do estimator da aula 3)

```python
predictor = estimator.deploy(
    initial_instance_count=1,
    instance_type="ml.g4dn.xlarge",     # GPU para inferência
)
# ~3-5 min subindo... a partir daqui: US$ 0,74/h ATÉ VOCÊ DELETAR
```

> Inferência é mais leve que treino: para brincar, `ml.m5.large` (CPU,
> US$ 0,12/h) serve tranquilamente para o MNIST. GPU em produção se justifica
> quando o volume/latência exigem.

## Como o container serve o modelo

No deploy, o container PyTorch de **inferência** procura no seu `source_dir` um
arquivo com funções de nomes mágicos (o nosso fica em
[`Projeto_Final/inference.py`](../Projeto_Final/inference.py)):

```python
def model_fn(model_dir):
    """Como CARREGAR o modelo (chamada 1x, quando o endpoint sobe)."""
    modelo = ClassificadorDeDigitos()
    modelo.load_state_dict(torch.load(f"{model_dir}/model.pt", map_location=...))
    return modelo.eval()

def predict_fn(dados, modelo):
    """Como PREVER (chamada a cada request)."""
    with torch.no_grad():
        return modelo(dados).argmax(dim=1)
```

(Existem também `input_fn`/`output_fn` para (de)serialização customizada;
os defaults entendem numpy/JSON e nos bastam.)

## Chamando o endpoint

```python
import numpy as np

imagem = np.random.rand(1, 1, 28, 28).astype(np.float32)   # (batch, canal, 28, 28)
resposta = predictor.predict(imagem)
print(resposta)          # ex.: [7] — "isso é um sete"
```

De **fora** do Python (da sua app Node!), chama-se via `InvokeEndpoint` — todo
SDK da AWS tem (`@aws-sdk/client-sagemaker-runtime` no npm 😉).

## Alternativas ao real-time (economize sabendo que existem)

| Opção | Como cobra | Quando usar |
|-------|-----------|-------------|
| **Real-time endpoint** | por hora ligado | tráfego constante, latência baixa |
| **Serverless inference** | por request | tráfego esporádico — **ótimo para estudo/hobby!** |
| **Batch transform** | duração do job | prever um arquivão inteiro 1x/dia, sem API |
| **Async inference** | por hora + fila | payloads grandes, latência flexível |

Para projetos pessoais, guarde o **serverless**: zero requisições = **zero custo**:

```python
from sagemaker.serverless import ServerlessInferenceConfig
predictor = estimator.deploy(
    serverless_inference_config=ServerlessInferenceConfig(memory_size_in_mb=2048),
)
```

## ⚠️ DELETAR — o passo que não é opcional

```python
predictor.delete_endpoint()
```

E **confira no console** (SageMaker → Inference → Endpoints): a lista tem que
estar **vazia**. Endpoint g4dn esquecido = US$ 532/mês. É o erro nº 1 de
iniciante em SageMaker — não seja a estatística.

## Pratique

Script completo: [`Projeto_Final/deploy_and_test.py`](../Projeto_Final/deploy_and_test.py) —
deploy, teste com imagens reais do MNIST e delete, tudo comentado.
Próxima aula: o checklist geral de limpeza.
