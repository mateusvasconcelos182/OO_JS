# Aula 5 — VRAM, OOM, mixed precision e boas práticas

Última aula conceitual antes da nuvem. Aqui mora o dia-a-dia de quem treina em
GPU: gerenciar a memória e extrair desempenho.

## O que ocupa a VRAM durante um treino?

1. **Os pesos do modelo** (float32 = 4 bytes por parâmetro; 1 bilhão de
   parâmetros ≈ 4 GB só de pesos!);
2. **Os gradientes** (mesmo tamanho dos pesos — dobrou);
3. **O estado do otimizador** (Adam guarda 2 médias por parâmetro — mais 2×!);
4. **As ativações**: os valores intermediários do forward, guardados para o
   backward (Módulo 3, aula 4!) — cresce com o **batch size**;
5. O próprio batch de dados.

Regra de bolso para treino com Adam: **VRAM ≈ 16–20 bytes por parâmetro**, mais
as ativações. É por isso que treinar modelos grandes exige placas de 40/80 GB
(e os gigantes, dezenas de placas).

## O erro que você VAI encontrar: OOM

```
torch.cuda.OutOfMemoryError: CUDA out of memory. Tried to allocate 2.00 GiB
```

Sem pânico. O checklist, em ordem:

1. **Diminua o batch size** (metade, e teste) — é o botão mais fácil;
2. Modelo menor / imagens menores;
3. **Mixed precision** (abaixo) — quase de graça;
4. Técnicas avançadas (gradient checkpointing, acumulação de gradientes) —
   para quando você crescer. 

E o clássico: `nvidia-smi` para ver se outro processo (ou um notebook Jupyter
esquecido) está segurando VRAM.

## Batch size na GPU: o equilíbrio

- **Grande demais** → OOM;
- **Pequeno demais** → a GPU fica ociosa (GPU-Util baixo) — você paga o exército
  para ficar parado;
- Na prática: **o maior batch que cabe na VRAM** costuma ser um bom começo
  (às vezes ajustando o learning rate junto).

## Mixed precision (AMP): metade dos bytes, o dobro da velocidade

Por padrão, tudo é **float32** (4 bytes). Mas a maior parte do treino funciona
em **float16/bfloat16** (2 bytes) sem perder qualidade. O *Automatic Mixed
Precision* do PyTorch decide operação a operação:

```python
scaler = torch.amp.GradScaler()

for imagens, labels in loader:
    with torch.autocast(device_type="cuda", dtype=torch.float16):
        logits = modelo(imagens)          # forward em float16 onde é seguro
        loss = loss_fn(logits, labels)
    scaler.scale(loss).backward()         # escala a loss (evita zeros no fp16)
    scaler.step(otimizador)
    scaler.update()
    otimizador.zero_grad()
```

Ganhos típicos: **~metade da VRAM e 1.5–3× de velocidade** — as GPUs modernas
têm hardware dedicado a float16 (Tensor Cores). Nas instâncias da AWS isso é
literalmente dinheiro: treino 2× mais rápido = metade da fatura.

## Boas práticas finais (o checklist do treino eficiente)

- [ ] Padrão `device` sempre (aula 3);
- [ ] Dados residentes na GPU durante o passo de treino (aula 4);
- [ ] `DataLoader(num_workers=4, pin_memory=True)` — carrega os próximos batches
      em paralelo na CPU enquanto a GPU treina no atual;
- [ ] Batch size: o maior que couber;
- [ ] Mixed precision quando a GPU suportar;
- [ ] `nvidia-smi` de olho: GPU-Util alto = dinheiro bem gasto;
- [ ] Salvar **checkpoints** periódicos (`torch.save`) — treino longo cai
      (spot instances da AWS caem MESMO, Módulo 5), e ninguém quer perder 6h.

## Fim da parte técnica!

Você agora entende: o que é ML, como redes aprendem, o que a GPU faz, o que é
CUDA, e como escrever PyTorch eficiente e portável. Falta o palco: **a nuvem**.

Próximo módulo: AWS do zero — conta, custos (MUITA atenção aqui), S3 e as
instâncias GPU.
