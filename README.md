# Framework de otimização de pás de hélice

Distribuição independente do framework da tese, derivada de `GTH14/MasterThesis_Gabriel_Haga` no commit `b6d70b50`. Inclui o pacote `optimization_propeller_blade` e o caso de referência DEAP com seu modelo `reference.in`.

## Instalação reproduzível em Ubuntu 24.04

O ambiente validado foi Ubuntu 24.04 x86_64 com Python 3.12.3. Os comandos partem da raiz do deployment. Em Ubuntu nativo, instale as ferramentas e bibliotecas abaixo. A imagem criada com [Dockerfile.dust-build](Dockerfile.dust-build) já inclui esses pré-requisitos.

```bash
sudo apt-get update
sudo apt-get install -y build-essential ca-certificates cmake gfortran git python3-venv \
    libblas-dev liblapack-dev libopenblas-dev libcgns-dev libhdf5-dev
```

### 1. Compilar o DUST

Use o commit `3b1d2e61f0b74a3c9fdde9c850951c73f8c6ad3e`, informado a partir do clone original na branch `main`. A revisão é identificada pelo SHA, pois não foi informada uma tag de versão. [Repositório oficial do DUST](https://public.gitlab.polimi.it/DAER/dust)

```bash
git clone https://public.gitlab.polimi.it/DAER/dust.git ../dust
git -C ../dust checkout --detach 3b1d2e61f0b74a3c9fdde9c850951c73f8c6ad3e
git -C ../dust rev-parse HEAD
```

Se já tiver o clone, use seu caminho em vez de clonar novamente. Se usar o ZIP original da validação, execute `sha256sum dust.zip` antes de extrair e confira o valor abaixo. O ZIP não contém metadados Git, então a validação usou o conteúdo do arquivo e a identificação do commit veio do clone original.

```text
6a4a6af750dcf15b23841b98b902b29a33e10ffd7f955802c160d75015133bbd  dust.zip
```

Com o código extraído ou clonado em `../dust`, compile em modo `Release`, sem preCICE, e instale em um diretório gravável:

```bash
cmake -S ../dust -B ../dust-build \
    -DCMAKE_BUILD_TYPE=Release -DWITH_PRECICE=NO \
    -DCMAKE_INSTALL_PREFIX="$PWD/../dust-install"
cmake --build ../dust-build --parallel 4
cmake --install ../dust-build
export DUST_BIN_DIR="$(realpath ../dust-install/bin)"
ls -l "$DUST_BIN_DIR"/{dust_pre,dust,dust_post}
```

### 2. Instalar o framework

Crie o ambiente Python na raiz do deployment. O arquivo de restrições registra as versões verificadas, incluindo DEAP 1.4.4, NumPy 2.5.5, SciPy 1.18.1, Matplotlib 3.11.2 e geomdl 5.5.1.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -c constraints-ubuntu24.04-py312.txt -r requirements.txt
.venv/bin/python -m pip check
.venv/bin/python -c 'import deap, optimization_propeller_blade'
```

Se o DUST já estiver instalado, defina `DUST_BIN_DIR` para o diretório com os três executáveis ou coloque-os no `PATH`. O caminho e as bibliotecas de execução precisam estar disponíveis no sistema que roda o Python, inclusive dentro do contêiner ou no nó do Slurm. [Site do DUST](https://www.dust.polimi.it/)

### 3. Rodar o teste local

Na raiz do deployment, os comandos abaixo iniciam um caso reduzido. O programa deve ser executado a partir da pasta que contém `reference.in`.

```bash
export RESULTS_DIR="$PWD/results"
export MPLBACKEND=Agg DEAP_POPULATION=1 DEAP_GENERATIONS=1
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1
cd examples/deap
../../.venv/bin/python Script_optimization_DEAP.py
```

O teste deve concluir 289 passos e gravar `results.dat` e `logbookfile.pkl` na pasta da execução, além de `post/post_dat_loads_base.dat` na pasta da avaliação. Na execução de referência, o índice de vibração foi aproximadamente 5,854 e o coeficiente de empuxo foi 0,003087, abaixo do limite de aceitação de 0,015.

O caso completo usa por padrão 330 indivíduos e 40 gerações. Cada execução grava `results.dat` em uma subpasta com data e hora. A coluna `Evaluation` aponta para o diretório relativo da avaliação, no formato `generation_000/eval_<data_e_hora>/`. Cada avaliação tem suas próprias pastas `inputs/`, `solver/` e `post/`.

## Execução em cluster com Slurm

Conecte-se por SSH e instale o ambiente na máquina remota. Na raiz do deployment, configure o DUST e submeta o mesmo caso reduzido.

```bash
export DEAP_POPULATION=2 DEAP_GENERATIONS=1
sbatch run-slurm.sh
squeue -u "$USER"
```

Use as opções de partição, memória e tempo do seu cluster. Por padrão, o job grava os resultados em `results/` na raiz. Para usar outro local, exporte `RESULTS_DIR` com um caminho absoluto acessível pelo nó de execução.

## Validação

Em Ubuntu 24.04 com Python 3.12 e DUST standalone, o caso DEAP com um indivíduo e uma geração completou o pré-processamento, os 289 passos do solver e o pós-processamento. A execução gravou as cargas, `results.dat` e `logbookfile.pkl`. O coeficiente de empuxo calculado ficou abaixo do limite de aceitação do caso. A submissão em um cluster Slurm ainda precisa ser verificada.
