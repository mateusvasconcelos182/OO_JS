# Aula 1 — AWS do zero: conta, regiões, IAM e o alerta de billing

⚠️ **A partir deste módulo, existe dinheiro real envolvido.** A ordem das aulas
foi pensada para você se proteger ANTES de criar qualquer coisa. Não pule.

## O que é a AWS

**AWS (Amazon Web Services)** é a maior plataforma de nuvem do mundo: você aluga
computação, armazenamento e serviços por hora/por uso, em vez de comprar hardware.
Para ML, isso significa alugar uma máquina com GPU de US$ 10.000+ por
alguns dólares a hora — e devolvê-la quando o treino acabar.

Serviços que este curso usa:

| Serviço | O que é | Para quê aqui |
|---------|---------|----------------|
| **S3** | Armazenamento de arquivos | Guardar datasets e modelos treinados |
| **EC2** | Máquinas virtuais | Entender as instâncias GPU (o SageMaker usa EC2 por baixo) |
| **IAM** | Usuários e permissões | Acesso seguro |
| **SageMaker** | Plataforma de ML | Treinar e fazer deploy (Módulo 6) |
| **CloudWatch** | Logs e métricas | Ver os logs dos treinos |

## Criando a conta

1. [aws.amazon.com](https://aws.amazon.com) → *Create an AWS Account*;
2. Precisa de: e-mail, **cartão de crédito** (cobranças em dólar) e telefone;
3. Escolha o plano de suporte **Basic (grátis)**.

O login criado é o **root user** — o "dono absoluto" da conta.
Regra de segurança: **ative MFA no root imediatamente** (IAM → Security
credentials → MFA, usando Google Authenticator ou similar) e depois **não use o
root no dia-a-dia**.

## Regiões

A AWS é dividida em **regiões** independentes (data centers em países
diferentes): `us-east-1` (Virgínia), `sa-east-1` (São Paulo), etc.

- Preços variam por região — GPU em São Paulo custa mais e tem menos oferta;
- Recomendo o curso inteiro em **`us-east-1`**: mais barata, tudo disponível;
- ⚠️ Recursos criados numa região **não aparecem** nas outras — se "sumiu",
  confira o seletor de região no topo do console.

## IAM: nunca trabalhe como root

**IAM (Identity and Access Management)** gerencia quem pode fazer o quê.
Depois de proteger o root, crie seu usuário de trabalho:

1. Console → IAM → Users → *Create user* (ex.: `mateus-dev`);
2. Marque acesso ao console + crie **access keys** (para o boto3/CLI depois);
3. Permissões, jeito simples para estudar: anexe as policies gerenciadas
   `AmazonSageMakerFullAccess` e `AmazonS3FullAccess`;
4. Ative MFA nesse usuário também.

> Princípio profissional: *least privilege* — dar só a permissão necessária.
> Full access em conta pessoal de estudo é ok; em empresa, não.

Você verá também **IAM Roles**: "usuários para serviços". Quando o SageMaker
acessa o S3 em seu nome, ele usa uma role (a *execution role* do Módulo 6).

## 💰 O ALERTA DE BILLING — faça AGORA

História clássica: alguém esquece um recurso ligado e descobre na fatura de
US$ 300. O antídoto leva 5 minutos:

### AWS Budgets

1. Console → *Billing and Cost Management* → **Budgets** → *Create budget*;
2. Template **Monthly cost budget**; valor: p. ex. **US$ 20**;
3. Seu e-mail para os alertas (avisa em 85% e 100% do valor).

Com isso, se algo ficar ligado sem querer, você fica sabendo **pelo e-mail** e
não pela fatura.

### As 3 regras anti-susto (decore)

1. **Criou, anote. Terminou, DELETE.** (checklist completo no Módulo 6, aula 5);
2. Recursos que cobram **por hora ligados** (instância EC2, notebook SageMaker,
   endpoint) são os perigosos. S3 parado custa centavos;
3. Confira a página de Billing 1×/semana enquanto estuda.

## Free tier

A conta nova tem 12 meses de camada grátis (S3 5 GB, algumas horas de máquinas
pequenas...). **GPU nunca é grátis** — mas o custo do curso inteiro, seguindo as
aulas e limpando os recursos, fica em **poucos dólares** (estimativas por aula
no Módulo 6).

## Checklist antes da próxima aula

- [ ] Conta criada, plano Basic
- [ ] MFA no root
- [ ] Usuário IAM criado, com MFA e access keys guardadas em local seguro
- [ ] **Budget mensal com alerta configurado** ← não avance sem isto!
- [ ] Região do console em `us-east-1`
