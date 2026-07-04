# Aula 4 — Ambiente Python: pip, venv e requirements.txt

Sem código nesta aula — mas ela evita 90% das dores de cabeça de iniciante.

## Traduzindo do mundo Node

| Node/JS | Python | O que faz |
|---------|--------|-----------|
| `npm` | `pip` | Instala pacotes |
| `package.json` (dependencies) | `requirements.txt` | Lista as dependências |
| `node_modules/` | `venv` (ambiente virtual) | Onde as dependências vivem |
| `npx` | `python3 -m <modulo>` | Roda ferramenta de um pacote |
| npmjs.com | pypi.org | Registro de pacotes |

## A grande diferença: pacotes são globais por padrão

No Node, `npm install` já joga tudo dentro do `node_modules/` do projeto.
No Python, `pip install` instala **no sistema inteiro** — e aí dois projetos
que precisam de versões diferentes do mesmo pacote entram em conflito.

A solução é o **ambiente virtual (venv)**: uma pasta que funciona como um
"node_modules com Python dentro".

## Fluxo de trabalho padrão

```bash
# 1. Na pasta do projeto, crie o venv (uma vez só)
python3 -m venv .venv

# 2. Ative o venv (toda vez que abrir o terminal)
source .venv/bin/activate        # Linux/Mac
# .venv\Scripts\activate         # Windows

# O prompt muda para (.venv) — agora pip instala SÓ aqui dentro

# 3. Instale as dependências
pip install numpy torch

# 4. Congele as versões no requirements.txt (como package.json + lock)
pip freeze > requirements.txt

# 5. Em outra máquina / outro dev: restaurar tudo
pip install -r requirements.txt

# 6. Sair do venv
deactivate
```

> Adicione `.venv/` no `.gitignore`, exatamente como você faz com `node_modules/`.

## requirements.txt deste curso

O arquivo [`requirements.txt`](../requirements.txt) na raiz do `Curso_ML/` tem
tudo que o curso usa:

```
numpy        # arrays e matemática vetorizada (Módulos 1-3)
torch        # PyTorch — redes neurais (Módulos 3-4)
matplotlib   # gráficos
boto3        # SDK da AWS (Módulo 5)
sagemaker    # SDK do SageMaker (Módulo 6)
```

## Jupyter Notebooks

Você já viu um `.ipynb` neste repo (`Modulo_9/Definicao/classesJS.ipynb`).
Em ML, notebooks são onipresentes: misturam texto, código executável por célula
e gráficos. O SageMaker (Módulo 6) é construído em volta deles.

```bash
pip install jupyter
jupyter notebook       # abre no navegador
```

Regra prática: **notebook para explorar, arquivo `.py` para produção.**
O código que treina de verdade no SageMaker será um `.py`.

## Checklist antes do Módulo 2

- [ ] `python3 --version` mostra 3.10 ou mais
- [ ] Criou e ativou um venv na pasta `Curso_ML/`
- [ ] `pip install -r requirements.txt` rodou sem erro
- [ ] `python3 -c "import numpy; print(numpy.__version__)"` funciona
