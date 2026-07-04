# Aula 4 — Benchmark CPU vs GPU: multiplicação de matrizes e o pedágio PCIe
# Rode com: python3 4_benchmark_cpu_vs_gpu.py
# Sem GPU: roda a parte de CPU e te avisa. Com GPU: tabela comparativa completa.
import time

import torch

tem_gpu = torch.cuda.is_available()
print(f"GPU disponível? {tem_gpu}")
if tem_gpu:
    print(f"GPU: {torch.cuda.get_device_name(0)}\n")
else:
    print("(rodando só CPU — use o Colab/Kaggle/SageMaker para ver a GPU voar)\n")


def cronometrar(funcao, n_repeticoes=3):
    """Mede o tempo médio de uma função, com warm-up e sincronização."""
    funcao()                                # warm-up: 1a chamada é sempre mais lenta
    if tem_gpu:
        torch.cuda.synchronize()            # espera a fila da GPU esvaziar
    t0 = time.perf_counter()
    for _ in range(n_repeticoes):
        funcao()
    if tem_gpu:
        torch.cuda.synchronize()            # de novo, antes de parar o cronômetro
    return (time.perf_counter() - t0) / n_repeticoes


# ---------- Experimento 1: matmul em tamanhos crescentes ----------
print(f"{'tamanho':>9} | {'CPU':>10} | {'GPU':>10} | speedup")
print("-" * 48)

for n in [256, 1024, 2048, 4096]:
    a_cpu = torch.randn(n, n)
    b_cpu = torch.randn(n, n)
    t_cpu = cronometrar(lambda: a_cpu @ b_cpu)

    if tem_gpu:
        a_gpu = a_cpu.to("cuda")
        b_gpu = b_cpu.to("cuda")
        t_gpu = cronometrar(lambda: a_gpu @ b_gpu)
        print(f"{n:>4}x{n:<4} | {t_cpu * 1000:>8.1f}ms | {t_gpu * 1000:>8.2f}ms | "
              f"{t_cpu / t_gpu:>6.1f}x")
    else:
        print(f"{n:>4}x{n:<4} | {t_cpu * 1000:>8.1f}ms | {'—':>10} |")

print("\nrepare: o tempo de CPU cresce ~8x cada vez que n dobra (matmul é O(n³)).")
if tem_gpu:
    print("e o speedup da GPU CRESCE com o tamanho: trabalho grande = GPU feliz.")

# ---------- Experimento 2: o pedágio da transferência ----------
if tem_gpu:
    n = 2048
    a_cpu = torch.randn(n, n)
    b_cpu = torch.randn(n, n)
    a_gpu, b_gpu = a_cpu.to("cuda"), b_cpu.to("cuda")

    # jeito certo: dados JÁ na VRAM, só computa
    t_residente = cronometrar(lambda: a_gpu @ b_gpu)

    # jeito errado: copiar para a GPU e trazer de volta A CADA operação
    def com_pedagio():
        return (a_cpu.to("cuda") @ b_cpu.to("cuda")).cpu()

    t_pedagio = cronometrar(com_pedagio)

    print(f"\n--- o pedágio PCIe (matmul {n}x{n}) ---")
    print(f"dados residentes na GPU: {t_residente * 1000:>8.2f}ms")
    print(f"copiando ida+volta:      {t_pedagio * 1000:>8.2f}ms "
          f"({t_pedagio / t_residente:.0f}x pior!)")
    print("regra de ouro: mande os dados para a GPU e DEIXE-OS lá.")

# ---------- Desafio ----------
# 1. Adicione n=8192 na lista (precisa de ~1.5 GB de RAM/VRAM). Speedup?
# 2. Com GPU: rode nvidia-smi em outro terminal DURANTE o benchmark e
#    assista o GPU-Util saltar.
# 3. Meça o MNIST do Módulo 3 com o padrão device desta aula. Batch 64:
#    quanto a GPU ganha? E com batch 512? (dica: batch maior = mais paralelismo)
