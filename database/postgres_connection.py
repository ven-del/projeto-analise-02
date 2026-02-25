import logging
import os

import pandas as pd
import psycopg2
from dotenv import load_dotenv

logger = logging.getLogger(__name__)


class PostgresConnection:
    """Gerencia a conexao e consultas ao banco de dados PostgreSQL."""

    def __init__(self) -> None:
        load_dotenv()
        self._host: str = os.getenv("POSTGRES_HOST")
        self._database: str = os.getenv("POSTGRES_DATABASE")
        self._user: str = os.getenv("POSTGRES_USER")
        self._password: str = os.getenv("POSTGRES_PASSWORD")
        self._port: str = os.getenv("PORT")
        self._connection = None

    def connect(self) -> None:
        """Estabelece a conexao com o PostgreSQL."""
        logger.info("Conectando ao PostgreSQL em '%s'...", self._host)
        try:
            self._connection = psycopg2.connect(
                host=self._host,
                database=self._database,
                user=self._user,
                password=self._password,
                port=self._port,
            )
            logger.info("Conexao com PostgreSQL estabelecida com sucesso.")
        except Exception as error:
            logger.error("Falha ao conectar ao PostgreSQL: %s", error)
            raise

    def fetch_sellers(self) -> pd.DataFrame:
        """Retorna o total de vendas por vendedor da Empresa 02 (PostgreSQL)."""
        query = """
            SELECT
                'Empresa 02' AS empresa,
                vendedor AS nome_vendedor,
                SUM(total) AS total_vendas
            FROM vendas.vi_relatorio_gestao
            GROUP BY vendedor
            ORDER BY total_vendas DESC
        """
        logger.info("Executando consulta de vendedores no PostgreSQL.")
        try:
            df = pd.read_sql(query, self._connection)
            logger.info(
                "Consulta no PostgreSQL retornou %d vendedor(es).", len(df)
            )
            return df
        except Exception as error:
            logger.error("Falha ao executar consulta no PostgreSQL: %s", error)
            raise

    def fetch_sales_by_year(self) -> pd.DataFrame:
        """Retorna o total de vendas agrupado por ano a partir do PostgreSQL."""
        query = """
            SELECT
                'Empresa 02' AS empresa,
                date_part('Year', data_venda) AS ano,
                sum(valor) AS total_vendas
            FROM vendas.nota_fiscal nf
            GROUP BY date_part('Year', data_venda)
        """
        logger.info("Executando consulta de vendas por ano no PostgreSQL.")
        try:
            df = pd.read_sql(query, self._connection)
            logger.info(
                "Consulta no PostgreSQL retornou %d registro(s).", len(df)
            )
            return df
        except Exception as error:
            logger.error("Falha ao executar consulta no PostgreSQL: %s", error)
            raise

    def close(self) -> None:
        """Encerra a conexao com o PostgreSQL."""
        if self._connection:
            self._connection.close()
            self._connection = None
            logger.info("Conexao com PostgreSQL encerrada.")

