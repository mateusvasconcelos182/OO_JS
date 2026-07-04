# Projeto Final — launch_training.py: dispara o training job na GPU
#
# Rode do notebook SageMaker (aula 2 do Módulo 6) ou da sua máquina com
# `aws configure` feito e `pip install sagemaker`.
#
# 💰 ml.g4dn.xlarge ≈ US$ 0,74/h, cobrada POR SEGUNDO só enquanto o job roda.
#    Este treino leva ~5-8 min => ~US$ 0,10. A máquina morre sozinha no final.
import sagemaker
from sagemaker.pytorch import PyTorch

sessao = sagemaker.Session()

# A execution role (Módulo 6, aulas 1-2):
# - dentro do notebook SageMaker, get_execution_role() resolve sozinho;
# - da sua máquina, cole a ARN da role criada na aula 2.
try:
    from sagemaker import get_execution_role
    role = get_execution_role()
except Exception:
    role = "arn:aws:iam::SUA_CONTA:role/service-role/AmazonSageMaker-ExecutionRole-XXXX"

print(f"role:   {role}")
print(f"bucket: {sessao.default_bucket()}")   # onde o modelo vai parar

# ---------- O Estimator: a "ficha técnica" do treino ----------
estimator = PyTorch(
    entry_point="train.py",            # o script da Etapa 1 (testado local!)
    source_dir=".",                    # manda esta pasta inteira (train + inference)
    role=role,
    instance_type="ml.g4dn.xlarge",    # 🎯 1x NVIDIA T4 — a GPU do curso
    instance_count=1,
    framework_version="2.5",           # container PyTorch pronto, CUDA incluso
    py_version="py311",
    hyperparameters={                  # viram --epochs 3 --batch-size 128 no train.py
        "epochs": 3,
        "batch-size": 128,
    },
    max_run=1800,                      # trava de segurança: mata o job em 30 min

    # ---- Quer 60-70% de desconto? Descomente o spot training (Módulo 5): ----
    # use_spot_instances=True,
    # max_wait=3600,                   # espera até 1h por capacidade spot
)

# ---------- Disparar! ----------
# O MNIST é baixado pelo próprio train.py dentro do container, então não
# passamos canais de dados. Com dataset próprio seria:
#   estimator.fit({"training": "s3://seu-bucket/dataset/"})
estimator.fit()

# ---------- Onde ficou o modelo ----------
print("\n🎉 treino concluído!")
print(f"modelo salvo em: {estimator.model_data}")   # s3://.../output/model.tar.gz
print("guarde esse caminho — o deploy_and_test.py usa o estimator/modelo daqui.")
print("nos logs acima, procure: 'device: cuda (Tesla T4)' e 'Billable seconds'.")
