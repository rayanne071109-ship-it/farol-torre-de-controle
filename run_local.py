"""Farol / Torre de Controle - versão local em pandas.

Faz o mesmo que os notebooks do Databricks, sem precisar do Databricks:
Bronze -> Silver -> Gold, com os dados de exemplo em data/raw/.

Rodar:  python run_local.py
"""
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
ARQUIVO = BASE / "data" / "raw" / "operacoes_2026-12-01.csv"

# Bronze: como chegou, só com data de ingestão
bronze = pd.read_csv(ARQUIVO)
bronze["data_ingestao"] = pd.Timestamp.now()
print(f"Bronze: {len(bronze)} linhas")

# Silver: tira duplicado, tira nulo, marca alerta
silver = bronze.drop_duplicates()
silver = silver[silver["valor"].notna()].copy()
silver["unidade"] = silver["unidade"].str.lower().str.strip()
silver["sensor"] = silver["sensor"].str.lower().str.strip()
silver["alerta"] = "ok"
silver.loc[silver["valor"] < 0, "alerta"] = "valor_negativo"
silver.loc[(silver["sensor"] == "vazao") & (silver["valor"] == 0), "alerta"] = "vazao_zero"
print(f"Silver: {len(silver)} linhas, {len(silver[silver['alerta'] != 'ok'])} alertas")

# Qualidade
assert silver["valor"].isna().sum() == 0
assert silver.duplicated().sum() == 0
print(f"Taxa de dados validos: {len(silver) / len(bronze) * 100:.1f}%")

# Gold: média, contagem e alertas por dia, unidade e sensor
silver["data"] = pd.to_datetime(silver["data_hora"]).dt.date
gold = (
    silver.groupby(["data", "unidade", "sensor"])
    .agg(
        valor_medio=("valor", "mean"),
        qtd_leituras=("valor", "size"),
        qtd_alertas=("alerta", lambda s: (s != "ok").sum()),
    )
    .reset_index()
)
print("\nGold - indicadores diarios:")
print(gold.to_string(index=False))
