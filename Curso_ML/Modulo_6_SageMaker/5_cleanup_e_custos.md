# Aula 5 — Cleanup: o checklist anti-fatura-surpresa

A aula mais curta e mais valiosa (em dólares) do curso. Marque esta página.

## O checklist de fim de sessão (2 minutos, toda vez)

Console → SageMaker (região `us-east-1` — e em QUALQUER outra que você usou!):

- [ ] **Inference → Endpoints** → lista **VAZIA** (deletar, não "parar" — endpoint
      não tem stop). É o item mais caro da lista;
- [ ] **Notebooks** → `curso-ml` em **Stopped**;
- [ ] **Training jobs** → nenhum `InProgress` que você não reconheça
      (jobs terminados não cobram — podem ficar no histórico);
- [ ] (Se usou Studio) → **Running apps/spaces** parados.

E uma vez por semana:

- [ ] **Billing → Bills**: o acumulado do mês faz sentido?
- [ ] E-mails do budget (Módulo 5, aula 1) — não caíram no spam?

## O checklist de fim de CURSO (desmontar tudo)

Quando quiser zerar a conta:

1. Endpoints: deletar (inclui **Endpoint configurations** e **Models** em
   Inference — são grátis, mas limpeza é limpeza);
2. Notebook instance: Stop → depois **Delete**;
3. S3: esvaziar e deletar os buckets do curso (inclusive o
   `sagemaker-us-east-1-...` que o SDK criou);
4. CloudWatch → Log groups `/aws/sagemaker/...`: deletar (centavos, mas enfim);
5. Budget pode ficar — é grátis e protege o futuro.

## Deletando via código (para os preguiçosos eficientes)

```python
import boto3

sm = boto3.client("sagemaker")

# o que está ligado agora?
for ep in sm.list_endpoints()["Endpoints"]:
    print("ENDPOINT LIGADO:", ep["EndpointName"], ep["EndpointStatus"])

for nb in sm.list_notebook_instances()["NotebookInstances"]:
    print("NOTEBOOK:", nb["NotebookInstanceName"], nb["NotebookInstanceStatus"])

# derrubando um endpoint pelo nome:
# sm.delete_endpoint(EndpointName="pytorch-inference-2026-...")
```

Cole esse trecho num notebook e rode no fim de cada sessão — 10 segundos para
dormir tranquilo.

## Tabela de referência: o que cobra o quê

| Recurso | Cobra quando | Perigo | Ação |
|---------|--------------|--------|------|
| Endpoint | ligado, 24/7 | 🔴🔴🔴 | DELETE ao terminar |
| Notebook instance | `InService` | 🔴🔴 | Stop ao terminar |
| Studio apps | rodando | 🔴🔴 | parar ao terminar |
| Training job | só enquanto roda | 🟢 | morre sozinho |
| S3 | por GB/mês | 🟢 | centavos; limpe no fim do curso |
| CloudWatch logs | por GB | 🟢 | idem |
| Budget/IAM/quotas | nunca | 🟢 | — |

## Formou! 🎓

Você saiu do "não sei nada" para: fundamentos de ML, redes neurais implementadas
na unha, PyTorch, GPU/CUDA, e treino + deploy em GPU na AWS com juízo financeiro.

**Último passo: o [Projeto Final](../Projeto_Final/)** — juntar tudo isso, do
dataset ao endpoint, num fluxo só.
