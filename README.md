# Consolidador de Vendas por Empresa

Aplicacao Python que conecta a dois bancos de dados distintos (MySQL e PostgreSQL), extrai dados de vendas por vendedor de cada empresa, consolida as informacoes em um unico DataFrame e gera um grafico de barras agrupadas com o comparativo de desempenho entre os vendedores.

---

## O que o projeto faz

1. Conecta ao banco de dados MySQL e busca o total de vendas agrupado por vendedor (Empresa 01).
2. Conecta ao banco de dados PostgreSQL e busca o total de vendas agrupado por vendedor (Empresa 02).
3. Consolida os dois conjuntos de dados em um unico DataFrame usando pandas.
4. Exibe o resultado consolidado no terminal.
5. Gera um grafico de barras agrupadas com o total de vendas por vendedor, separado por empresa.

---

## Arquitetura

```
projeto_02/
|
|-- app.py                        # Ponto de entrada da aplicacao
|-- requirements.txt              # Dependencias do projeto
|-- .env                          # Variaveis de ambiente (nao versionado)
|
|-- database/
|   |-- __init__.py               # Marca o diretorio como pacote Python
|   |-- mysql_connection.py       # Classe MySQLConnection
|   |-- postgres_connection.py    # Classe PostgresConnection
```

### Fluxo de execucao

```
app.py
  |
  |-- fetch_sellers_data()
  |     |-- MySQLConnection.connect()
  |     |-- MySQLConnection.fetch_sellers()   --> DataFrame Empresa 01
  |     |-- MySQLConnection.close()
  |     |
  |     |-- PostgresConnection.connect()
  |     |-- PostgresConnection.fetch_sellers() --> DataFrame Empresa 02
  |     |-- PostgresConnection.close()
  |     |
  |     `-- pd.concat([df_mysql, df_pg])       --> DataFrame consolidado
  |
  `-- plot_sellers(df)
        `-- Grafico de barras agrupadas por vendedor e empresa
```

### Modulo `database`

| Classe | Arquivo | Responsabilidade |
|---|---|---|
| `MySQLConnection` | `mysql_connection.py` | Gerencia conexao e consultas ao MySQL |
| `PostgresConnection` | `postgres_connection.py` | Gerencia conexao e consultas ao PostgreSQL |

Ambas as classes seguem o mesmo contrato:
- `connect()` — estabelece a conexao com o banco.
- `fetch_sellers()` — retorna um DataFrame com o total de vendas por vendedor.
- `close()` — encerra a conexao.

---

## Tecnologias

| Tecnologia | Versao | Uso |
|---|---|---|
| Python | 3.x | Linguagem principal |
| pandas | 3.0.1 | Manipulacao e consolidacao de dados |
| matplotlib | 3.10.8 | Geracao do grafico de barras |
| numpy | 2.4.2 | Calculo de posicionamento das barras no grafico |
| mysql-connector-python | 9.6.0 | Conexao com o banco MySQL |
| psycopg | 3.3.3 | Conexao com o banco PostgreSQL |
| python-dotenv | 1.2.1 | Leitura de credenciais via arquivo `.env` |

---

## Configuracao

As credenciais dos bancos de dados sao carregadas a partir de um arquivo `.env` na raiz do projeto. Crie o arquivo com as seguintes variaveis:

```env
# MySQL
MYSQL_HOST=
MYSQL_DATABASE=
MYSQL_USER=
MYSQL_PASSWORD=

# PostgreSQL
POSTGRES_HOST=
POSTGRES_DATABASE=
POSTGRES_USER=
POSTGRES_PASSWORD=
PORT=
```

---

## Como executar

**1. Crie e ative o ambiente virtual:**

```bash
python -m venv venv
# Windows
venv\Scripts\activate
```

**2. Instale as dependencias:**

```bash
pip install -r requirements.txt
```

**3. Configure o arquivo `.env`** com as credenciais dos bancos de dados.

**4. Execute a aplicacao:**

```bash
python app.py
```

O terminal exibira o DataFrame consolidado e, em seguida, o grafico sera aberto em uma janela separada.
