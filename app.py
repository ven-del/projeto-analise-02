import logging

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd

from database.mysql_connection import MySQLConnection
from database.postgres_connection import PostgresConnection

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def fetch_sellers_data() -> pd.DataFrame:
    """Busca os dados de vendedores de ambas as empresas e retorna um DataFrame unificado."""
    mysql_conn = MySQLConnection()
    pg_conn = PostgresConnection()

    try:
        mysql_conn.connect()
        df_mysql = mysql_conn.fetch_sellers()
    finally:
        mysql_conn.close()

    try:
        pg_conn.connect()
        df_pg = pg_conn.fetch_sellers()
    finally:
        pg_conn.close()

    df_combined = pd.concat([df_mysql, df_pg], ignore_index=True)
    logger.info("DataFrame consolidado com %d registro(s).", len(df_combined))
    return df_combined


def plot_sellers(df: pd.DataFrame) -> None:
    """Gera um gráfico de barras agrupadas com o total de vendas por vendedor e empresa."""
    empresas = sorted(df["empresa"].unique())
    vendedores = (
        df.groupby("nome_vendedor")["total_vendas"]
        .sum()
        .sort_values(ascending=False)
        .index.tolist()
    )

    n_vendedores = len(vendedores)
    n_empresas = len(empresas)
    width = 0.35
    x = np.arange(n_vendedores)

    fig, ax = plt.subplots(figsize=(max(12, n_vendedores * 1.2), 7))

    colors = ["#2196F3", "#FF9800"]

    for i, empresa in enumerate(empresas):
        df_emp = df[df["empresa"] == empresa].set_index("nome_vendedor")
        valores = [
            float(df_emp.loc[v, "total_vendas"]) if v in df_emp.index else 0.0
            for v in vendedores
        ]
        offset = (i - n_empresas / 2 + 0.5) * width
        bars = ax.bar(
            x + offset,
            valores,
            width,
            label=empresa,
            color=colors[i % len(colors)],
            edgecolor="white",
        )
        ax.bar_label(
            bars,
            fmt=lambda v: f"R$ {v:,.0f}" if v > 0 else "",
            padding=4,
            fontsize=7,
            rotation=90,
        )

    ax.set_title(
        "Total de Vendas por Vendedor — Consolidado por Empresa",
        fontsize=14,
        fontweight="bold",
        pad=15,
    )
    ax.set_xlabel("Vendedor", fontsize=11)
    ax.set_ylabel("Total de Vendas (R$)", fontsize=11)
    ax.set_xticks(x)
    ax.set_xticklabels(vendedores, rotation=45, ha="right", fontsize=9)
    ax.yaxis.set_major_formatter(
        mticker.FuncFormatter(lambda v, _: f"R$ {v:,.0f}")
    )
    ax.legend(title="Empresa", fontsize=10)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.spines[["top", "right"]].set_visible(False)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    df = fetch_sellers_data()
    print(df.to_string(index=False))
    plot_sellers(df)
