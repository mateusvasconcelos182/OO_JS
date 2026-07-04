# Curso: Machine Learning, Redes Neurais e GPU/CUDA na AWS (SageMaker)

Curso de auto-estudo que vai do **zero absoluto** até treinar e fazer deploy de uma
rede neural em uma **GPU na AWS usando o SageMaker**.

As explicações são em português, mas os termos técnicos ficam em inglês
(backpropagation, epoch, endpoint...) — é assim que você vai encontrá-los na
documentação, nos artigos e nas vagas de emprego.

## Como estudar

Siga os módulos **na ordem**. Cada aula tem:

- Um arquivo `.md` — a teoria, com analogias com JavaScript quando ajudar;
- Muitas vezes um arquivo `.py` — código comentado que você deve **rodar e modificar**.

> A regra de ouro: não avance sem rodar o código da aula. Ler não é aprender ML;
> rodar, quebrar e consertar é.

## Roadmap

| Módulo | Assunto | Precisa de |
|--------|---------|------------|
| [Modulo_1](Modulo_1_Python_para_JS_devs/) | Python para quem vem do JavaScript + numpy | Só o seu computador |
| [Modulo_2](Modulo_2_Fundamentos_de_ML/) | Fundamentos de Machine Learning | Só o seu computador |
| [Modulo_3](Modulo_3_Redes_Neurais/) | Redes Neurais (do zero e com PyTorch) | Só o seu computador (CPU) |
| [Modulo_4](Modulo_4_GPU_e_CUDA/) | GPU e CUDA | Conceitos: nada. Prática: uma GPU NVIDIA (local ou na nuvem) |
| [Modulo_5](Modulo_5_AWS_Basico/) | AWS básico (conta, IAM, S3, instâncias GPU) | Conta AWS (cuidado com custos!) |
| [Modulo_6](Modulo_6_SageMaker/) | SageMaker: treinar e fazer deploy na nuvem | Conta AWS (custa dinheiro) |
| [Projeto_Final](Projeto_Final/) | Classificador de imagens treinado em GPU no SageMaker | Tudo acima |

**Módulos 1 a 3 rodam de graça no seu computador**, sem GPU e sem AWS.
Só toque na AWS quando chegar no Módulo 5 — e leia os avisos de custo antes.

## Preparando o ambiente local

Você precisa de Python 3.10+ instalado. Depois:

```bash
# Dentro da pasta Curso_ML/
python3 -m venv .venv           # cria um ambiente virtual (como node_modules, mas para Python)
source .venv/bin/activate       # ativa (Windows: .venv\Scripts\activate)
pip install -r requirements.txt # instala as dependências (como npm install)
```

Para testar:

```bash
python3 -c "import numpy, torch; print('tudo pronto!')"
```

## Aviso importante sobre custos na AWS

Os módulos 5 e 6 usam serviços **pagos**. O curso sempre indica o preço aproximado
e ensina a limpar os recursos depois de usar. Duas regras que evitam sustos na fatura:

1. **Configure um billing alert ANTES de criar qualquer recurso** (Módulo 5, aula 1).
2. **Endpoint e notebook ligados cobram por hora, mesmo parados.** Sempre delete ao terminar
   (Módulo 6, aula 5 tem o checklist).
