import logging
import os

import mysql.connector
import pandas as pd
from dotenv import load_dotenv

logger = logging.getLogger(__name__)


class MySQLConnection:
    """Gerencia a conexao e consultas ao banco de dados MySQL."""

    def __init__(self) -> None:
        load_dotenv()
        self._host: str = os.getenv("MYSQL_HOST")
        self._database: str = os.getenv("MYSQL_DATABASE")
        self._user: str = os.getenv("MYSQL_USER")
        self._password: str = os.getenv("MYSQL_PASSWORD")
        self._connection = None

    def connect(self) -> None:
        """Estabelece a conexao com o MySQL."""
        logger.info("Conectando ao MySQL em '%s'...", self._host)
        try:
            self._connection = mysql.connector.connect(
                host=self._host,
                database=self._database,
                user=self._user,
                password=self._password,
            )
            logger.info("Conexao com MySQL estabelecida com sucesso.")
        except Exception as error:
            logger.error("Falha ao conectar ao MySQL: %s", error)
            raise

    def fetch_sellers(self) -> pd.DataFrame:
        """Retorna o total de vendas por vendedor da Empresa 01 (MySQL)."""
        query = """
            SELECT
                'Empresa 01' AS empresa,
                nome_vendedor,
                SUM(valor_venda) AS total_vendas
            FROM datadt_curso_python.vendas
            GROUP BY nome_vendedor
            ORDER BY total_vendas DESC
        """
        logger.info("Executando consulta de vendedores no MySQL.")
        try:
            df = pd.read_sql(query, self._connection)
            logger.info(
                "Consulta no MySQL retornou %d vendedor(es).", len(df)
            )
            return df
        except Exception as error:
            logger.error("Falha ao executar consulta no MySQL: %s", error)
            raise

    def fetch_sales(self) -> pd.DataFrame:
        """Retorna todos os registros de vendas do MySQL."""
        query = """
            SELECT
                id_venda, cod_produto, nome_produto, categoria_produto,
                segmento_produto, marca_produto, cod_vendedor, nome_vendedor,
                cod_loja, cidade_loja, estado_loja, data_venda, valor_venda
            FROM datadt_curso_python.vendas
        """
        logger.info("Executando consulta de vendas no MySQL.")
        try:
            df = pd.read_sql(query, self._connection)
            logger.info(
                "Consulta no MySQL retornou %d registro(s).", len(df)
            )
            return df
        except Exception as error:
            logger.error("Falha ao executar consulta no MySQL: %s", error)
            raise

    def close(self) -> None:
        """Encerra a conexao com o MySQL."""
        if self._connection:
            self._connection.close()
            self._connection = None
            logger.info("Conexao com MySQL encerrada.")
