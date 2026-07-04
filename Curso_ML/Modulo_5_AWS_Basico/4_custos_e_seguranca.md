# Aula 4 — Custos e segurança: os hábitos que salvam

Aula curta e grave. Dois riscos reais para quem estuda ML na AWS:
**a fatura surpresa** e **as credenciais vazadas**. Os dois são 100% evitáveis.

## Parte 1 — Custos

### O modelo mental certo

> Na AWS, **tempo ligado = dinheiro**, mesmo sem uso.
> Uma instância parada "sem fazer nada" cobra igual a uma trabalhando.

O que cobra **por hora ligado** (perigo):

- Instâncias EC2, notebooks SageMaker (instance/Studio), **endpoints** de
  inferência (o vilão nº 1 do iniciante — deploy que ficou no ar);
- O que cobra **por uso** (tranquilo): training jobs (morrem sozinhos ao
  terminar!), S3 (centavos), CloudWatch logs.

### Os hábitos

1. **Budget com alerta** (Módulo 5, aula 1) — já era para estar feito;
2. **Sessão de estudo = abrir e fechar**: terminou o dia, rode o checklist de
   cleanup (Módulo 6, aula 5) — endpoints deletados? notebooks parados?;
3. **Cheque a fatura semanalmente**: Billing → *Bills* mostra o acumulado do mês
   por serviço. Números estranhos = investigue na hora;
4. **Tag nos recursos** (`projeto: curso-ml`) — para saber o que é seu e o que
   pode deletar sem medo;
5. Preferir **training jobs** (efêmeros) a notebooks ligados para treinos longos.

### Estimativa honesta do curso inteiro

| Item | Custo aproximado |
|------|------------------|
| S3 (megabytes por meses) | ~US$ 0,01 |
| Notebook `ml.t3.medium` (algumas horas) | ~US$ 0,25 |
| Training jobs GPU (MNIST, alguns treinos) | ~US$ 0,50 |
| Endpoint GPU (1–2h no total, deletando após) | ~US$ 1,50 |
| **Total, sendo disciplinado** | **~US$ 2–5** |

O mesmo curso "esquecendo um endpoint g4dn ligado por um mês": **+US$ 550**.
A diferença entre os dois cenários é só disciplina.

## Parte 2 — Segurança de credenciais

### A regra de ouro

> **Access keys NUNCA entram em código, NUNCA entram no git.**

O ataque é automatizado: bots varrem o GitHub 24/7 procurando keys da AWS.
Uma key vazada num commit público é encontrada **em minutos** e usada para minerar
cripto na sua conta — faturas de milhares de dólares. (O histórico do git conta:
apagar o arquivo no commit seguinte NÃO apaga a key do histórico!)

### O jeito certo

```python
# ❌ NUNCA:
s3 = boto3.client("s3", aws_access_key_id="AKIA...", aws_secret_access_key="...")

# ✅ SEMPRE: sem credenciais no código
s3 = boto3.client("s3")
```

O boto3 procura credenciais sozinho, nesta ordem:

1. Variáveis de ambiente (`AWS_ACCESS_KEY_ID`...);
2. O arquivo `~/.aws/credentials` — criado pelo `aws configure` (**é este que
   você usa na sua máquina**);
3. A **IAM Role** da máquina — dentro do SageMaker/EC2 não existe key nenhuma:
   a máquina tem uma role anexada. Por isso os scripts do Módulo 6 não têm uma
   credencial sequer.

### Reforços

- `.gitignore` com `.env`, `*.pem`, `credentials` (e nunca commitar `~/.aws`);
- MFA em tudo (root e usuário IAM — aula 1);
- Vazou ou desconfiou? IAM → keys do usuário → **Deactivate** na hora, crie
  outra. Keys são descartáveis;
- Em empresa: SSO/roles temporárias em vez de keys de longa duração.

## Checklist de saída do módulo

- [ ] Budget ativo e testado
- [ ] Sei o que cobra por hora vs por uso
- [ ] Quota de `ml.g4dn.xlarge` pedida (aula 3)
- [ ] `aws configure` feito; nenhuma key em nenhum arquivo de código
- [ ] Bucket S3 criado (aula 2)

Tudo pronto? **Módulo 6: SageMaker.** A parte divertida começa agora.
