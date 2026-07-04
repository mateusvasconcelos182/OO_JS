# Projeto Final — deploy_and_test.py: endpoint + teste real + DELETE
#
# ⚠️ ENDPOINT COBRA POR HORA LIGADO ATÉ SER DELETADO (Módulo 6, aula 4).
#    Este script faz o ciclo completo numa sessão: deploy -> testa -> deleta.
#    Rode e fique até o final. Custo do ciclo: ~US$ 0,10.
#
# Uso: python3 deploy_and_test.py s3://caminho/do/model.tar.gz
#      (o caminho que o launch_training.py imprimiu no final)
import sys

import numpy as np
import sagemaker
from sagemaker.pytorch import PyTorchModel
from torchvision import datasets, transforms

if len(sys.argv) < 2:
    sys.exit("uso: python3 deploy_and_test.py s3://.../output/model.tar.gz")
model_data = sys.argv[1]

try:
    from sagemaker import get_execution_role
    role = get_execution_role()
except Exception:
    role = "arn:aws:iam::SUA_CONTA:role/service-role/AmazonSageMaker-ExecutionRole-XXXX"

# ---------- O Model: modelo do S3 + código de inferência ----------
modelo_sm = PyTorchModel(
    model_data=model_data,             # o model.tar.gz do training job
    role=role,
    entry_point="inference.py",        # as funções model_fn/predict_fn
    source_dir=".",
    framework_version="2.5",
    py_version="py311",
)

# ---------- Deploy (a partir daqui: cobrando por hora!) ----------
print("subindo o endpoint (~3-5 min)...")
predictor = modelo_sm.deploy(
    initial_instance_count=1,
    instance_type="ml.m5.large",       # CPU (US$ 0,12/h) dá conta do MNIST;
    # instance_type="ml.g4dn.xlarge",  # troque para GPU se quiser comparar latência
)
print(f"endpoint no ar: {predictor.endpoint_name}")

try:
    # ---------- Teste com dígitos REAIS do conjunto de teste ----------
    teste = datasets.MNIST("./data", train=False, download=True,
                           transform=transforms.ToTensor())
    imagens = np.stack([teste[i][0].numpy() for i in range(10)])   # (10,1,28,28)
    gabarito = [teste[i][1] for i in range(10)]

    previsoes = predictor.predict(imagens.astype(np.float32))

    print("\nprevisto | gabarito")
    acertos = 0
    for prev, real in zip(previsoes, gabarito):
        ok = "✓" if prev == real else "✗"
        acertos += prev == real
        print(f"    {prev}    |    {real}     {ok}")
    print(f"\n{acertos}/10 acertos — seu modelo, treinado em GPU, servindo via API!")

finally:
    # ---------- DELETE — o passo inegociável ----------
    resposta = input("\ndeletar o endpoint agora? (s/n) ")
    if resposta.strip().lower().startswith("s"):
        predictor.delete_endpoint()
        print("endpoint deletado. 💚 confira no console: Inference -> Endpoints = vazio.")
    else:
        print("⚠️  ENDPOINT AINDA LIGADO E COBRANDO! delete no console ou rode:")
        print(f"    aws sagemaker delete-endpoint --endpoint-name {predictor.endpoint_name}")
