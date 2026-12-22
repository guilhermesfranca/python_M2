# Aula: ambientes virtuais, pacotes e configuração em Python

Fala, parceria! Vamos desmontar essa Matrix peça por peça. A ideia não é decorar um monte de comandos: é construir uma imagem mental de **quem faz o quê**, experimentar e depois usar esse entendimento nos exercícios.

Esta aula acompanha os três exercícios do material: `construct`, `loading` e `oracle`. Ela traz exemplos pequenos e pistas de implementação, mas não entrega os três programas completos. Assim você consegue praticar e explicar suas escolhas na avaliação.

Não tem problema se precisar reler uma seção. Quando alguma coisa parecer abstrata, rode o exemplo, mude um valor e observe o que aconteceu.

## Mapa da jornada

1. Entender programa, processo, interpretador, módulo e pacote.
2. Criar e entender um ambiente virtual.
3. Investigar o Python em execução para o exercício 0.
4. Entender instalação de dependências, pip e Poetry.
5. Trabalhar com NumPy, pandas e matplotlib para o exercício 1.
6. Entender variáveis de ambiente, `.env` e segredos para o exercício 2.
7. Testar os programas e se preparar para explicá-los.

### O mapa em uma figura

```text
Seu código Python
      |
      | é executado por
      v
Interpretador Python de um ambiente
      |
      | procura módulos e pacotes disponíveis nesse ambiente
      v
Biblioteca padrão + dependências instaladas

Processo do programa <--- variáveis de ambiente
                               ^
                               |
               terminal, sistema ou arquivo .env
```

Uma distinção importante: **ambiente virtual** e **variáveis de ambiente** são coisas diferentes, apesar de compartilharem a palavra “ambiente”.

- O ambiente virtual organiza um interpretador e suas dependências.
- As variáveis de ambiente são valores de configuração que um processo recebe.
- A ativação de um ambiente virtual altera algumas variáveis do terminal, mas uma coisa não é sinônimo da outra.

---

# Parte 1 — O chão antes dos exercícios

## 1. Arquivo, programa, processo e interpretador

Um arquivo `ola.py` é texto salvo em disco. Por exemplo:

```python
print("Olá, Matrix!")
```

Quando você executa:

```bash
python3 ola.py
```

o sistema operacional inicia um **processo**: uma execução daquele programa, com sua própria memória, configuração e estado. O processo usa o **interpretador Python** para executar as instruções.

Uma analogia:

| Conceito | Analogia |
|---|---|
| Arquivo `.py` | Receita escrita |
| Interpretador | Pessoa que sabe ler e executar a receita |
| Processo | Uma execução daquela receita na cozinha |
| Dependência | Ingrediente ou ferramenta que a receita precisa |
| Variável de ambiente | Informação entregue à cozinha, como a temperatura desejada |

Uma mesma receita pode ser executada em cozinhas diferentes. Da mesma forma, o mesmo arquivo Python pode rodar com interpretadores diferentes — e encontrar pacotes ou versões diferentes.

### `python` e `python3` são o mesmo?

Às vezes sim, às vezes não. Eles são nomes de comandos que o terminal resolve para executáveis. Isso depende do sistema e do `PATH`, que veremos adiante.

No macOS, exemplos úteis são:

```bash
python3 --version
command -v python3
python3 -c "import sys; print(sys.executable)"
```

O caminho e a versão exibidos na sua máquina podem ser diferentes dos exemplos do enunciado. Isso é normal. O requisito geral é **Python 3.10 ou mais recente**.

> Nos comandos a seguir, `python3` representa o Python que você escolheu. Dentro de um ambiente virtual ativado, use `python` para se referir ao Python desse ambiente. Confirme com `python -c "import sys; print(sys.executable)"` quando tiver dúvida.

## 2. Módulos, pacotes e importação

Um **módulo** é uma unidade de código que você pode importar. A biblioteca padrão do Python já traz vários deles:

```python
import sys

print(sys.version)
```

Aqui:

1. `import sys` disponibiliza o módulo pelo nome `sys`.
2. O ponto em `sys.version` acessa um atributo desse módulo.
3. `print` exibe o valor.

Um **pacote Python** organiza módulos, geralmente em diretórios. Já uma **distribuição instalável** é o que ferramentas como pip instalam. No dia a dia, as pessoas chamam as duas coisas de “pacote”, mas os nomes de instalação e de importação podem ser diferentes.

Exemplo importante:

```bash
python -m pip install python-dotenv
```

```python
from dotenv import load_dotenv
```

O nome instalado é `python-dotenv`; o nome importado é `dotenv`.

Os módulos `sys`, `os`, `site` e `importlib` pertencem à biblioteca padrão. Já `numpy`, `pandas`, `matplotlib` e `python-dotenv` são dependências externas: precisam estar disponíveis no ambiente em que o programa roda.

Quando você escreve `import`, o Python procura o módulo em locais configurados para aquele processo, incluindo os caminhos de pacotes aplicáveis. Ter um pacote instalado para **outro** Python não garante que este Python o encontre.

## 3. Funções, retorno, decisões e tipos

Esses conceitos aparecem nos três exercícios.

### Função: recebe algo, faz um trabalho, pode devolver algo

```python
def saudacao(nome: str) -> str:
    return f"Olá, {nome}!"


mensagem = saudacao("Neo")
print(mensagem)
```

- `nome: str`: anotação dizendo que a entrada esperada é texto.
- `-> str`: anotação dizendo que a função retorna texto.
- `return`: entrega um resultado para quem chamou a função.
- `print`: mostra algo na tela. **Não é a mesma coisa que retornar.**
- `f"..."`: permite colocar valores entre chaves dentro do texto.

Uma função que só imprime e não retorna um resultado útil pode ser anotada com `-> None`.

Anotações de tipo ajudam ferramentas como mypy, mas o Python normalmente **não obriga automaticamente** que os valores respeitem essas anotações em tempo de execução. Ainda é necessário validar entradas quando isso importar.

### `if`: escolher um caminho

```python
temperatura = 18

if temperatura < 20:
    print("Está frio")
else:
    print("Não está frio")
```

O Python avalia a condição, que resulta em `True` ou `False`, e executa o bloco correspondente. A indentação define os blocos.

Exemplo que faz distinção entre dois textos:

```python
modo = "production"

if modo == "production":
    print("Configuração de produção")
elif modo == "development":
    print("Configuração de desenvolvimento")
else:
    print("Modo inválido")
```

`=` atribui um valor; `==` compara valores.

### `try` e `except`: lidar com erros esperados

```python
texto = "abc"

try:
    numero = int(texto)
except ValueError:
    print("O texto não representa um número inteiro.")
else:
    print(f"Número convertido: {numero}")
```

Se `int(texto)` lançar `ValueError`, o bloco correspondente trata o problema. Capture erros **específicos e esperados**, mostre uma mensagem útil e não finja que deu tudo certo. Evite um `except Exception` genérico para esconder qualquer falha.

No exercício 1, por exemplo, uma dependência ausente exige uma mensagem clara. Uma falha diferente dentro de uma biblioteca não deve ser automaticamente descrita como “pacote não instalado”.

### Ponto de entrada

```python
def main() -> None:
    print("Programa iniciado")


if __name__ == "__main__":
    main()
```

Quando o arquivo é executado diretamente, a condição é verdadeira e `main()` roda. Quando ele é importado como módulo, o bloco não roda automaticamente. Isso ajuda a organizar e testar código.

---

# Parte 2 — Exercício 0: o ambiente virtual

## 4. Qual problema um ambiente virtual resolve?

Imagine dois projetos:

```text
Projeto A precisa de uma versão de uma biblioteca.
Projeto B precisa de outra versão incompatível.
```

Se os dois dependerem da mesma instalação compartilhada, atualizar uma biblioteca para A pode quebrar B.

Um ambiente virtual criado com `venv` oferece a cada projeto seu próprio espaço para instalar pacotes e um Python associado a esse espaço:

```text
Python base
  ├── ambiente do projeto A ── pacotes de A
  └── ambiente do projeto B ── pacotes de B
```

**Isolamento não significa uma máquina virtual nem uma barreira de segurança.** O ambiente virtual normalmente usa a instalação base do Python e isola principalmente a instalação e a busca de pacotes. Seu código ainda pode acessar arquivos, rede e outros recursos permitidos ao usuário.

Também existem exceções ao isolamento padrão: um ambiente criado com `--system-site-packages` pode enxergar pacotes do sistema.

## 5. Criando e usando um `venv`

Os comandos desta seção são para macOS/Linux. Execute-os no terminal, a partir da raiz do repositório, para praticar no diretório do exercício 0:

```bash
cd python_module_08/ex0
python3 --version
python3 -m venv matrix_env
source matrix_env/bin/activate
python -c "import sys; print(sys.executable)"
```

Desmontando o comando:

```text
python3 -m venv matrix_env
   |     |   |       |
   |     |   |       +-- diretório do ambiente a criar
   |     |   +---------- módulo da biblioteca padrão que cria o ambiente
   |     +-------------- executa o módulo como programa
   +-------------------- Python usado como base
```

Ao ativar, o nome do ambiente geralmente aparece no começo do prompt. Isso é uma pista visual, **não é a prova definitiva** de qual Python está rodando.

Para sair do ambiente ativado:

```bash
deactivate
```

Sair da ativação não apaga o diretório nem desinstala os pacotes. Também não muda processos que já estavam em execução.

No Windows, a ativação varia conforme o terminal:

```bat
rem Prompt de Comando (cmd.exe)
matrix_env\Scripts\activate.bat
```

```powershell
# PowerShell
.\matrix_env\Scripts\Activate.ps1
```

No PowerShell, a política local de execução de scripts pode exigir configuração apropriada; não altere políticas de segurança sem entender ou ter permissão.

### Preciso ativar?

Não. Ativar é uma conveniência: muda o ambiente do terminal, especialmente o `PATH`, para facilitar encontrar os executáveis do `venv`. Também é possível chamar o Python do ambiente diretamente, no macOS/Linux:

```bash
./matrix_env/bin/python -c "import sys; print(sys.executable)"
```

Esse comando usa o Python do ambiente mesmo sem `source .../activate`. Por isso, confiar somente na aparência do prompt ou na variável `VIRTUAL_ENV` não cobre todos os casos.

Não coloque o diretório `matrix_env` no Git nem o entregue: ele é recriável, pode conter caminhos específicos da sua máquina e costuma ser grande. Configure o `.gitignore` aplicável antes de adicionar arquivos.

## 6. `PATH`: como o terminal encontra um programa

Pense no `PATH` como uma lista ordenada de pastas. Quando você digita `python`, o terminal procura um executável com esse nome nos diretórios dessa lista.

Ao ativar o ambiente, o diretório de executáveis do `venv` é colocado no início do `PATH` daquele terminal. Assim, `python` tende a encontrar o Python do ambiente antes de outro Python instalado.

```text
Antes:
PATH -> ... pasta do Python base ...

Depois de ativar:
PATH -> pasta matrix_env/bin -> ... pasta do Python base ...
```

Isso afeta o terminal atual e os processos iniciados a partir dele. Abrir outro terminal não garante que o ambiente estará ativado lá.

## 7. As três informações centrais do `sys`

Experimente fora e dentro do `venv`:

```bash
python -c "import sys; print('executável:', sys.executable); print('prefixo:', sys.prefix); print('base:', sys.base_prefix)"
```

| Expressão | O que representa |
|---|---|
| `sys.executable` | Caminho do executável usado pelo processo atual |
| `sys.prefix` | Prefixo de instalação associado ao Python em execução |
| `sys.base_prefix` | Prefixo da instalação base |

Em um `venv` criado normalmente com a ferramenta padrão, `sys.prefix` aponta para o ambiente virtual e `sys.base_prefix` para a instalação base. Fora dele, normalmente os dois coincidem.

Isso permite uma comparação:

```python
import sys

esta_no_venv = sys.prefix != sys.base_prefix
print(esta_no_venv)
```

Leia a expressão como: “o prefixo atual é diferente do prefixo base?”. O resultado é um `bool`: `True` ou `False`.

Essa é a técnica apropriada para o cenário padrão de `venv` do exercício. Não transforme isso em promessa de reconhecer toda ferramenta de isolamento Python já criada.

### Percorrendo um exemplo com calma

Suponha estes valores ilustrativos:

```text
sys.prefix      = /projetos/ex0/matrix_env
sys.base_prefix = /opt/python
```

Comparação: `"/projetos/ex0/matrix_env" != "/opt/python"` resulta em `True`. Nesse caso, o programa segue o caminho “dentro do ambiente”.

Fora do `venv`, se os dois prefixos forem `/opt/python`, a comparação resulta em `False`, e o programa segue o caminho “fora do ambiente”.

## 8. Caminhos e nome do ambiente

Para construir a saída, diferencie:

```text
Caminho completo: /projetos/ex0/matrix_env
Nome final:       matrix_env
```

O módulo `os` oferece ferramentas para manipular caminhos:

```python
import os

caminho = "/projetos/ex0/matrix_env"
print(os.path.basename(caminho))
```

Resultado desse exemplo: `matrix_env`. Use o caminho real do ambiente em execução no seu programa, não uma string fixa do exemplo.

`os.path` segue as convenções do sistema em que o Python está rodando. Um caminho ilustrativo Unix pode não ser interpretado como caminho Unix em um Python Windows; teste no sistema relevante.

## 9. Onde ficam os pacotes?

Em geral, pacotes instalados ficam em diretórios chamados `site-packages`. O local exato varia conforme o sistema, a instalação e o ambiente.

```python
import site

print(site.getsitepackages())
```

Essa função devolve uma **lista** de caminhos, não necessariamente um caminho único. Em algumas instalações pode haver mais de um. Não presuma que o primeiro caminho é sempre o único válido nem invente um caminho fixo contendo, por exemplo, `python3.11`.

Para entender a diferença entre global e virtual, execute a inspeção uma vez com o Python base e outra com o Python do `venv` e compare os resultados. Com a opção `--system-site-packages`, o ambiente virtual pode incluir também locais do sistema. O exercício quer que você mostre a diferença; documente claramente de qual execução cada caminho veio.

Experimento sem ativação, a partir de `ex0`:

```bash
python3 -c "import site; print('Python escolhido:', site.getsitepackages())"
./matrix_env/bin/python -c "import site; print('venv:', site.getsitepackages())"
```

O primeiro comando usa o `python3` encontrado pelo terminal. Se já houver outro ambiente ativo, ele pode não ser o Python base; confira `sys.executable` e saia desse ambiente antes da comparação.

## 10. Traduzindo o exercício 0 em passos

O arquivo a entregar é `ex0/construct.py`. O enunciado limita os módulos a `sys`, `os` e `site`, além de permitir `print()`.

Pense no programa como uma árvore:

```text
Início
  |
  +-- Obter caminho do Python atual
  +-- Comparar prefixo atual e base
        |
        +-- Diferentes: mostrar estado dentro do ambiente,
        |   nome, caminho e localização de instalação de pacotes
        |
        +-- Iguais: mostrar estado fora do ambiente e instruções
            de criação e ativação para os sistemas pedidos
```

Na comparação, não confunda “caminho do Python”, “caminho do ambiente” e “nome do ambiente”: são informações relacionadas, mas distintas.

### Teste mínimo

No diretório `ex0`, com o ambiente criado:

```bash
# Primeiro, em um terminal sem venv ativado:
python3 construct.py

# Depois, usando diretamente o Python do venv:
./matrix_env/bin/python construct.py
```

Você também pode ativar o ambiente e repetir o segundo teste com `python construct.py`. Os caminhos reais diferem de máquina para máquina. Compare o **significado** da saída e os campos solicitados, não apenas uma cópia literal dos caminhos do exemplo.

Perguntas para explicar a um colega:

1. Qual comparação você usou para detectar o `venv`?
2. Por que o caminho para `site-packages` não deve ser fixo?
3. Por que o programa ainda detecta o ambiente ao chamar `./matrix_env/bin/python`, mesmo sem ativação?
4. O que muda quando você executa `deactivate`?

---

# Parte 3 — Exercício 1: dependências e análise de dados

## 11. O que é uma dependência?

Se seu programa usa `pandas`, ele depende da biblioteca estar instalada e ser compatível com o Python e com as demais bibliotecas.

Uma dependência pode ter suas próprias dependências:

```text
seu programa
    └── biblioteca A
            └── biblioteca B
```

A biblioteca A é uma dependência direta do seu programa; B é uma dependência transitiva, se ela for necessária por causa de A.

### Por que versões importam?

Uma versão mais nova pode corrigir defeitos, mas também mudar comportamentos ou requisitos. Uma máquina que instala versões diferentes pode se comportar de modo diferente.

Exemplos de restrições em um arquivo de dependências:

```text
numpy==2.0.2
pandas>=2.0,<3.0
```

- `==`: pede uma versão específica.
- `>=` e `<`: delimitam uma faixa.

Esses números são **exemplos de sintaxe**, não uma recomendação de versões para seu Python. Antes de escolher versões, verifique a compatibilidade das bibliotecas com o interpretador usado.

Fixar apenas as versões diretas não garante, por si só, que todas as dependências transitivas serão idênticas em todas as máquinas.

## 12. pip e `requirements.txt`

`pip` é uma ferramenta para instalar e gerenciar distribuições Python. Um arquivo `requirements.txt` costuma listar as dependências para uma instalação.

No diretório que contém o arquivo:

```bash
python -m pip install -r requirements.txt
python -m pip list
```

Em `python -m pip`, o `pip` é executado usando **aquele Python**. Isso reduz o risco de instalar em um interpretador e executar o programa com outro.

O arquivo de requisitos não é um programa Python. Ele é lido pelo pip. O nome `requirements.txt` é uma convenção; neste exercício é também um nome exigido.

`pip freeze` lista distribuições instaladas no ambiente, normalmente com versões fixas. Porém, pode incluir pacotes que você instalou para outros testes, então não significa automaticamente “dependências diretas mínimas do projeto”.

## 13. Poetry e `pyproject.toml`

Poetry é uma ferramenta de gerenciamento de projeto e dependências. Ele usa `pyproject.toml` para configuração do projeto e pode resolver dependências, gerenciar um ambiente e produzir um arquivo de lock.

Comparação útil sem caricatura:

| Assunto | pip com requirements | Poetry |
|---|---|---|
| Instalação | Instala distribuições a partir das especificações | Resolve e instala dependências do projeto |
| Arquivo pedido pelo exercício | `requirements.txt` | `pyproject.toml` |
| Ambiente virtual | Costuma ser criado à parte, por exemplo com `venv` | Pode criar ou usar um ambiente para o projeto |
| Reprodutibilidade | Depende de como versões e transitivas são registradas | Usa `poetry.lock` para registrar resolução; plataformas e compatibilidade ainda importam |

Pip também resolve dependências; a diferença **não** é que só o Poetry sabe resolvê-las. `pyproject.toml` é um padrão do ecossistema Python, não um formato exclusivo do Poetry.

Com Poetry instalado, uma forma de iniciar um projeto é:

```bash
poetry --version
poetry init
```

O `poetry init` é interativo. Siga os campos apresentados pela sua versão e configure uma faixa de Python compatível. Depois, no diretório do projeto:

```bash
poetry add numpy pandas matplotlib
poetry install --no-root
poetry run python loading.py
```

`--no-root` instala as dependências sem instalar o próprio projeto como pacote; pode ser útil para um exercício formado por um script. Confira `poetry install --help` na sua versão. Se o projeto já estiver configurado como pacote instalável, siga a configuração correspondente.

O enunciado demonstra `poetry install` sem `--no-root`: configure seu projeto para que esse fluxo também funcione na versão de Poetry usada na avaliação. A configuração exata de um projeto sem pacote instalável varia entre versões; consulte a ajuda da versão instalada e teste em um diretório limpo. O `pyproject.toml` e o `requirements.txt` precisam descrever dependências compatíveis entre si.

O enunciado lista `pyproject.toml`, não lista explicitamente o lock como arquivo obrigatório. Confirme as regras de entrega do seu curso para decidir se ele também deve ser incluído. Não trate um lock local não entregue como garantia de reprodução para o avaliador.

## 14. Quando uma dependência está faltando

Se fizer:

```python
import biblioteca_inexistente
```

o programa pode parar com `ModuleNotFoundError`. O exercício pede uma mensagem útil e instruções tanto de pip quanto de Poetry.

Uma forma de estudar o mecanismo:

```python
try:
    import biblioteca_inexistente
except ModuleNotFoundError as erro:
    if erro.name == "biblioteca_inexistente":
        print("Dependência ausente: biblioteca_inexistente")
    else:
        raise
```

O teste de `erro.name` importa: uma biblioteca instalada também pode falhar porque **uma dependência interna dela** está faltando. Nesse caso, não é correto afirmar automaticamente que a biblioteca principal está ausente. Da mesma maneira, erros de importação por instalação quebrada não devem ser escondidos como sucesso.

Esse é um exemplo didático, não uma dependência real a ser adicionada ao projeto. Para seu programa, pense em como verificar as bibliotecas exigidas **antes** de tentar usá-las e informar o usuário caso alguma falte.

`importlib` é autorizado no exercício e pode ajudar a importar módulos por nome. Se usá-lo, estude a diferença entre verificar se um módulo pode ser encontrado e realmente conseguir importá-lo: encontrar não garante que a importação funcionará.

### Comparando versões

Muitas bibliotecas expõem `__version__`:

```python
import numpy

print(numpy.__version__)
```

Isso exige NumPy instalado no Python em execução. Não assuma que toda biblioteca do mundo expõe esse atributo. As versões exibidas pelo seu programa devem ser as realmente instaladas, não as versões ilustrativas do enunciado.

## 15. NumPy: construindo dados numéricos

NumPy trabalha com arrays e operações numéricas. Uma forma de criar dados simulados:

```python
import numpy as np

gerador = np.random.default_rng(42)
leituras = gerador.normal(loc=100, scale=10, size=1_000)

print("Quantidade:", leituras.size)
print("Média:", leituras.mean())
print("Primeiras leituras:", leituras[:5])
```

O que acontece:

1. `default_rng(42)` cria um gerador de números pseudoaleatórios com uma semente.
2. `normal(...)` gera valores seguindo uma distribuição normal, com média teórica `loc` e desvio padrão teórico `scale`.
3. `size=1_000` pede mil valores; o `_` só melhora a leitura do número.
4. `leituras[:5]` pega os cinco primeiros.
5. `leituras.mean()` calcula a média dos dados gerados, que pode não ser exatamente 100.

A semente ajuda a reproduzir uma sequência em um mesmo contexto de versão e gerador; não é uma promessa universal de resultados idênticos para qualquer versão futura.

No exercício 1, **NumPy precisa ser a origem do conjunto de dados simulado**: não substitua a geração por uma lista fixa ou `range()`. O exemplo mostra uma das possibilidades, não uma obrigação de usar exatamente esses valores.

## 16. pandas: dando forma de tabela aos dados

Uma tabela tem linhas e colunas:

```text
linha | leitura
------+--------
  0   |  95.1
  1   | 103.4
  2   |  98.7
```

Um `DataFrame` é uma estrutura do pandas para representar dados tabulares. Continuando o exemplo anterior:

```python
import pandas as pd

tabela = pd.DataFrame({"leitura": leituras})
print(tabela.head())
print("Média:", tabela["leitura"].mean())
print("Descrição:")
print(tabela["leitura"].describe())
```

- `{"leitura": leituras}` associa o nome de coluna aos dados gerados.
- `head()` mostra as primeiras linhas.
- `tabela["leitura"]` seleciona a coluna.
- `describe()` apresenta estatísticas resumidas.

Note o fluxo: **NumPy gera os dados → pandas organiza e analisa**. Não é necessário baixar um conjunto de dados para cumprir o caminho padrão.

## 17. matplotlib: transformando dados em gráfico

Continuando com a mesma `tabela`:

```python
import matplotlib.pyplot as plt

figura, eixo = plt.subplots()
eixo.hist(tabela["leitura"], bins=20)
eixo.set_title("Distribuição das leituras")
eixo.set_xlabel("Leitura")
eixo.set_ylabel("Quantidade")
figura.tight_layout()
figura.savefig("matrix_analysis.png")
plt.close(figura)
```

Um histograma divide os valores em faixas (`bins`) e mostra quantos caem em cada faixa. Ele ajuda a enxergar a distribuição, não a ordem temporal.

`savefig` grava a imagem em relação ao **diretório de trabalho atual** do processo, que não precisa ser a pasta em que o arquivo `.py` está salvo. Confirme onde você executou o programa e se o arquivo foi realmente criado.

Em máquinas sem interface gráfica, a configuração do backend do matplotlib pode importar. Como aqui o objetivo é salvar uma imagem, não é necessário abrir uma janela com `plt.show()`.

## 18. Traduzindo o exercício 1 em passos

Arquivos pedidos: `ex1/loading.py`, `ex1/requirements.txt` e `ex1/pyproject.toml`. Os módulos autorizados incluem `pandas`, `numpy`, `matplotlib`, `requests`, `sys` e `importlib`.

```text
Início
  -> informar que a verificação começou
  -> verificar/importar dependências e mostrar versões disponíveis
  -> se faltar algo: orientar instalação e encerrar sem fingir sucesso
  -> gerar dados com NumPy
  -> organizar/analisar com pandas
  -> gerar e salvar gráfico com matplotlib
  -> mostrar resultado e explicar pip x Poetry
```

`requests` é opcional caso você decida buscar dados externos. Sem API, não invente uma linha de sucesso de rede. Também não é necessário instalar ou usar `requests` apenas para cumprir o caminho padrão.

Casos para testar:

1. Um ambiente limpo, sem as bibliotecas: mensagem útil, sem traceback por dependência esperada.
2. Instalação via `requirements.txt`: execute, verifique estatísticas e abra a imagem gerada.
3. Ambiente configurado via Poetry: execute usando `poetry run` e confira a imagem.
4. Verifique que as versões mostradas correspondem às bibliotecas realmente usadas.
5. Confira se a saída explica a diferença entre as ferramentas, não apenas lista seus nomes.

O material abre uma exceção para erros de importação do flake8/mypy neste exercício; isso não autoriza ignorar os demais erros dessas ferramentas.

---

# Parte 4 — Exercício 2: variáveis e segredos

## 19. O que é uma variável de ambiente?

É um par **nome e valor** disponível para um processo. Por exemplo:

```text
MATRIX_MODE = development
LOG_LEVEL   = DEBUG
```

No Python, valores obtidos do ambiente são textos quando existem. Uma variável inexistente pode produzir `None`, dependendo da função usada.

```python
import os

modo = os.getenv("MATRIX_MODE")
print(modo)
```

Se a variável não existir, `modo` será `None`. Uma alternativa:

```python
import os

modo = os.getenv("MATRIX_MODE", "development")
print(modo)
```

Agora o padrão é `"development"` **quando a variável estiver ausente**. Se ela existir com texto vazio, o resultado é `""`, não o padrão. Seu programa deve decidir se uma configuração vazia é válida.

Não use um padrão para um segredo como se fosse uma credencial válida. Diferencie uma opção não sensível com padrão seguro de um valor obrigatório que precisa gerar aviso ou erro.

## 20. De onde vêm essas variáveis?

Um processo normalmente recebe uma cópia do ambiente do processo que o iniciou. No macOS/Linux:

```bash
MATRIX_MODE=production LOG_LEVEL=WARNING python3 oracle.py
```

Essas atribuições precedem o comando e fornecem valores àquela execução. Nesse formato, não é necessário escrever segredos no comando — e **não faça isso com segredos reais**, pois comandos podem ficar no histórico do shell ou expostos em outras situações.

Outra forma de experimentar com valor não sensível:

```bash
export MATRIX_MODE=development
python3 oracle.py
```

O `export` torna a variável disponível aos processos iniciados por aquele terminal. Essa configuração não altera automaticamente outros terminais já abertos.

Em Python, alterar `os.environ` muda o ambiente do processo atual e do que ele iniciar depois, mas não muda o ambiente do terminal pai. Um programa filho não consegue simplesmente reconfigurar o shell que o iniciou.

## 21. O que é um arquivo `.env`?

Um `.env` é um arquivo de texto com configurações, frequentemente usado em desenvolvimento. Exemplo **fictício**, sem credenciais reais:

```dotenv
MATRIX_MODE=development
DATABASE_URL=sqlite:///local.db
API_KEY=troque-por-um-valor-de-teste
LOG_LEVEL=DEBUG
ZION_ENDPOINT=https://example.com
```

O sistema operacional não carrega esse arquivo automaticamente só porque ele existe. No exercício, o programa deve usar a biblioteca **python-dotenv**, e não um parser manual:

```python
from dotenv import load_dotenv

load_dotenv()
```

Depois disso, o programa pode ler os valores com `os.getenv`. A forma padrão de `load_dotenv()` procura um `.env`; a localização procurada pode depender do contexto de execução. Para uma demonstração confiável, execute e teste a partir do diretório do exercício e confirme qual arquivo está sendo carregado. Se precisar de um caminho explícito, consulte a API da biblioteca e mantenha a regra de precedência clara.

### Precedência: ambiente existente versus `.env`

Por padrão, `load_dotenv()` **não sobrescreve** uma variável que já existe no ambiente do processo. Assim:

```text
.env:                  MATRIX_MODE=development
ambiente do processo:  MATRIX_MODE=production
resultado:             production
```

Essa é a precedência solicitada pelo exercício. A opção `override=True` mudaria esse comportamento, portanto não use essa opção se quiser preservar a regra pedida.

Uma variável existente mas vazia também merece teste: por padrão, ela existe e não é substituída pelo valor no arquivo. Defina uma validação explícita para esse caso.

## 22. `.env.example`, `.gitignore` e o que realmente é segredo

O projeto deve incluir um `.env.example` com **nomes e exemplos fictícios**, sem credenciais reais. Outra pessoa pode copiá-lo para `.env` e preencher seus próprios valores:

```bash
cp .env.example .env
```

No `.gitignore` aplicável ao diretório do exercício, uma regra típica é:

```gitignore
.env
```

O `.env.example` não tem o mesmo nome de `.env`, portanto essa regra específica não o ignora. Não inclua segredos no exemplo.

Importante: `.gitignore` impede que arquivos **não rastreados** correspondentes sejam adicionados normalmente; ele **não remove do histórico nem deixa de rastrear** um arquivo que já foi adicionado ao Git. Se um segredo verdadeiro foi exposto, removê-lo do arquivo não basta: considere-o comprometido e providencie sua revogação/rotação conforme o serviço e as regras da equipe.

Variáveis de ambiente não são um cofre mágico. Elas ajudam a separar configuração do código, mas podem vazar por logs, diagnósticos, permissões inadequadas ou outros meios. Em produção, use também o mecanismo de gerenciamento de segredos apropriado para sua infraestrutura.

## 23. Validação: presente não significa válido

Para o exercício, pense em cada configuração:

| Variável | O que representa | Perguntas para validar |
|---|---|---|
| `MATRIX_MODE` | Modo de operação | É `development` ou `production`? Está vazio? |
| `DATABASE_URL` | Endereço de conexão | Existe? Está vazio? Pode conter senha? |
| `API_KEY` | Credencial para serviço externo | Existe? Está vazia? Nunca será impressa? |
| `LOG_LEVEL` | Verbosidade de logs | É um nível reconhecido pela sua implementação? |
| `ZION_ENDPOINT` | Endereço do serviço | Existe e faz sentido para sua demonstração? |

Exemplo de validação de uma variável obrigatória:

```python
import os

api_key = os.getenv("API_KEY")

if api_key is None or not api_key.strip():
    print("Erro: API_KEY precisa estar configurada.")
else:
    print("API_KEY configurada; valor não exibido.")
```

`strip()` remove espaços nas extremidades para fins da verificação. Essa verificação **não prova que a chave é válida**, apenas que há um valor não vazio.

O mesmo cuidado vale para os outros campos:

- Ter `DATABASE_URL` não prova que o banco está conectado.
- Ter `API_KEY` não prova que houve autenticação.
- Ter `ZION_ENDPOINT` não prova que a rede está online.
- Não encontrar um segredo óbvio não prova que nenhum segredo foi incorporado ao código.
- Ter modo `production` configurado não prova que todo o sistema está seguro.

Se o programa apenas lê configuração, diga “configurado” ou “não configurado”. Só informe conexão, autenticação ou verificação de segurança bem-sucedida se tiver realmente realizado e validado a operação. O exemplo de saída do enunciado não substitui essa verificação.

Uma URL de banco pode conter usuário e senha. Não imprima a URL completa sem antes garantir que informações sensíveis não serão expostas. Na dúvida, mostre apenas que ela foi configurada.

## 24. Desenvolvimento e produção

São contextos diferentes de execução:

| Contexto | Ideia |
|---|---|
| Desenvolvimento | Ambiente para construir e testar, normalmente com dados de teste |
| Produção | Ambiente que atende uso real; falhas e vazamentos podem afetar pessoas |

O exercício exige que a diferença seja **visível na saída**. Por exemplo, você pode mostrar uma mensagem diferente para cada modo e uma política de log claramente indicada. A política concreta deve ser implementada de verdade; não adianta escrever “logs protegidos” se nada os protege.

Evite usar credenciais de produção localmente. Um valor de configuração inválido, como `MATRIX_MODE=banana`, deve produzir uma mensagem clara em vez de ser tratado silenciosamente como produção ou desenvolvimento.

Uma estratégia possível: escolher e documentar um padrão para uma opção não sensível como o modo; reportar explicitamente campos obrigatórios ausentes; e encerrar com erro quando não for possível continuar com segurança. O enunciado permite mostrar avisos ao testar sem configuração, mas não pede que você finja que uma conexão aconteceu.

## 25. Traduzindo o exercício 2 em passos

Arquivos pedidos: `ex2/oracle.py`, `ex2/requirements.txt`, `ex2/.env.example` e `ex2/.gitignore`. O enunciado autoriza `os`, `sys`, `python-dotenv` e operações com arquivos.

```text
Início
  -> carregar .env usando python-dotenv sem sobrescrever ambiente existente
  -> ler as cinco variáveis solicitadas
  -> distinguir ausência, valor vazio e valor inválido
  -> mostrar avisos/erros sem revelar segredos
  -> mostrar uma diferença real entre development e production
  -> informar somente verificações que aconteceram de fato
```

No arquivo de dependências, lembre-se: instala-se `python-dotenv`, mas importa-se `dotenv`.

### Matriz de testes

Execute no diretório `ex2`, com a dependência instalada no Python correto:

| Cenário | O que verificar |
|---|---|
| Sem `.env` e sem variáveis relevantes | Avisos claros para o que estiver ausente; nenhuma falsa conexão |
| `.env` com valores fictícios de desenvolvimento | Configuração carregada e modo exibido |
| `.env` diz `development`; terminal diz `production` | O modo do terminal prevalece |
| `MATRIX_MODE` inválido | Erro claro, sem troca silenciosa de modo |
| Chave ausente ou vazia | Aviso/erro, sem imprimir chave |
| URL contendo senha fictícia | A senha não aparece na saída |

Teste precedência com valores **não sensíveis**:

```bash
MATRIX_MODE=production python oracle.py
```

Para o teste “sem configuração”, lembre-se de que o terminal pode já ter variáveis exportadas. Use um terminal apropriado e confira quais variáveis não sensíveis estão presentes antes de concluir que o programa leu o arquivo.

---

# Parte 5 — Qualidade, testes e entrega

## 26. flake8 e mypy sem mistério

O material pede padrão flake8 e anotações de tipo verificáveis com mypy.

- **flake8** procura problemas de estilo e alguns erros comuns.
- **mypy** analisa anotações e inconsistências de tipo sem precisar executar todos os caminhos do programa.
- Nenhum dos dois substitui executar o programa e testar seu comportamento.

Se as ferramentas estiverem instaladas no ambiente de desenvolvimento, execute-as nos arquivos correspondentes:

```bash
python -m flake8 construct.py
python -m mypy construct.py
```

Repita para os outros arquivos, respeitando a exceção do enunciado para erros de importação no exercício 1. Se a ferramenta não existir nesse Python, verifique em qual ambiente ela foi instalada. Ferramentas de desenvolvimento não precisam virar dependências de execução dos programas só por serem usadas na checagem.

Uma função com tipos claros:

```python
def descrever_modo(modo: str) -> str:
    if modo == "production":
        return "Produção"
    return "Outro modo"
```

Isso apenas demonstra anotações: para o exercício 2, lembre-se de validar explicitamente os modos permitidos, em vez de aceitar qualquer texto como válido.

## 27. Teste comportamento, não só a aparência

Para cada programa, pergunte:

1. **Caminho feliz:** o que acontece quando tudo está disponível?
2. **Ausência:** o que acontece quando algo necessário falta?
3. **Entrada inválida:** o programa avisa, ou inventa um resultado?
4. **Ambiente diferente:** estou executando com o Python que imagino?
5. **Dados sensíveis:** alguma saída revela uma senha, chave ou URL com credencial?

Um bom teste descreve o cenário e o resultado esperado antes de executar. Por exemplo:

```text
Cenário: Python do venv chamado diretamente, sem ativar o terminal.
Esperado: construct reconhece o ambiente virtual.
Por quê: a detecção deve olhar o Python em execução, não apenas o prompt.
```

## 28. Lista de conferência antes da entrega

**Geral**

- [ ] Estou usando Python 3.10 ou mais recente.
- [ ] Respeitei os módulos autorizados em cada exercício.
- [ ] Coloquei os arquivos com os nomes e nos diretórios pedidos.
- [ ] Usei anotações de tipo e rodei as verificações disponíveis.
- [ ] Consigo explicar o código sem depender da IA.

**Exercício 0**

- [ ] Testei fora e dentro do `venv`, inclusive sem ativá-lo.
- [ ] Mostrei executável, informações do ambiente e instruções aplicáveis.
- [ ] Investiguei os caminhos de pacotes reais, sem fixar versão ou sistema.
- [ ] O diretório do ambiente virtual não está sendo entregue.

**Exercício 1**

- [ ] Os dados simulados vêm do NumPy, não de uma lista fixa ou `range()`.
- [ ] pandas analisa os dados e matplotlib salva uma imagem que eu conferi.
- [ ] Sem dependências, há uma mensagem útil e instruções de instalação.
- [ ] Mostrei versões reais e expliquei pip e Poetry.
- [ ] Testei `requirements.txt` e o fluxo de Poetry solicitado.

**Exercício 2**

- [ ] Uso `python-dotenv`, sem implementar meu próprio parser de `.env`.
- [ ] Leio e valido as cinco variáveis pedidas.
- [ ] Variáveis já presentes no ambiente têm precedência sobre `.env`.
- [ ] A diferença entre desenvolvimento e produção aparece de verdade.
- [ ] `.env.example` contém apenas dados fictícios e `.env` está ignorado.
- [ ] Não imprimo segredos nem declaro conexões que não foram testadas.

---

# Parte 6 — Prática guiada e revisão

## 29. Exercícios pequenos para fazer antes dos programas

Tente resolver cada um antes de olhar as respostas.

### Desafio 1 — Decisão

Uma variável chamada `prefixo` vale `/projeto/venv`, e `base` vale `/python`. Qual é o resultado de `prefixo != base`? Qual seria o resultado se ambos valessem `/python`?

### Desafio 2 — Python escolhido

Você instalou um pacote com o pip do ambiente A, mas executou um programa com o Python do ambiente B. Por que o `import` pode falhar? Qual comando curto ajuda a descobrir qual Python está executando?

### Desafio 3 — Ativação

Você executa `./matrix_env/bin/python construct.py` sem ativar o `venv`. Por que um teste baseado apenas no prompt pode dar a resposta errada?

### Desafio 4 — Dados

Descreva em uma frase o papel de NumPy, pandas e matplotlib em uma análise simples.

### Desafio 5 — Configuração

O `.env` contém `MATRIX_MODE=development`, mas o processo já recebeu `MATRIX_MODE=production`. Após `load_dotenv()` com a configuração padrão, qual valor deve prevalecer?

### Desafio 6 — Segurança

Se `API_KEY` existe e não está vazia, já podemos afirmar “autenticado”? E se `.env` está no `.gitignore`, isso apaga um segredo anteriormente enviado ao Git?

## 30. Respostas comentadas

1. `True`, pois os textos são diferentes; depois `False`, pois são iguais. Essa é a ideia da comparação entre prefixos.
2. Os pacotes estão associados a ambientes, e B pode não enxergar os pacotes de A. Use `python -c "import sys; print(sys.executable)"` com o mesmo `python` que roda o programa.
3. A ativação muda o terminal, mas chamar o executável diretamente já usa o Python do ambiente. O prompt pode não indicar isso.
4. NumPy gera os números; pandas os organiza e analisa; matplotlib transforma os dados em uma visualização.
5. `production`, pois o carregamento padrão não sobrescreve a variável já existente.
6. Não. A existência da chave não prova autenticação. Também não: `.gitignore` não apaga arquivos rastreados nem histórico. Um segredo exposto deve ser tratado como comprometido.

## 31. Glossário de bolso

| Termo | Explicação simples |
|---|---|
| Interpretador | Executável que roda o código Python |
| Processo | Instância de um programa em execução |
| Módulo | Unidade de código Python importável |
| Pacote | Organização de módulos; no uso comum, também pode significar distribuição instalável |
| Dependência | Biblioteca ou componente necessário para executar algo |
| `venv` | Ferramenta da biblioteca padrão para criar ambiente virtual |
| `PATH` | Lista de diretórios usada pelo terminal para encontrar comandos |
| `site-packages` | Diretório usado para pacotes instalados |
| pip | Ferramenta de instalação e gerenciamento de distribuições |
| Poetry | Ferramenta de gerenciamento de projeto e dependências |
| Lock | Registro de uma resolução de dependências |
| Variável de ambiente | Nome e valor disponíveis para um processo |
| `.env` | Arquivo com valores de configuração, que precisa ser carregado |
| Segredo | Informação que precisa de proteção, como uma chave de API |
| NumPy | Biblioteca para computação numérica |
| pandas | Biblioteca para trabalhar com dados tabulares |
| matplotlib | Biblioteca para criar gráficos |

## 32. Roteiro para explicar na avaliação

Treine falando em voz alta, com suas próprias palavras:

1. “Tenho dois projetos com dependências diferentes; o ambiente virtual ajuda porque...”
2. “Ativar altera a busca de comandos no terminal, mas posso usar o Python do ambiente diretamente...”
3. “Meu programa compara estes prefixos porque...”
4. “Eu gero os dados com NumPy, analiso com pandas e salvo o gráfico com matplotlib...”
5. “Meu arquivo de dependências ajuda outra pessoa a instalar o projeto, mas preciso considerar versões...”
6. “Uma variável já presente no processo prevalece sobre o `.env` porque...”
7. “Não imprimo a chave e não digo que houve conexão sem testá-la porque...”

Se travar em uma frase, volte à seção correspondente, rode o exemplo e explique novamente. Entender vem com repetição e experimentação — na marra, mas com método!
