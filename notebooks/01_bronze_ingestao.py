# 01 - Bronze: ingestão
# Databricks notebook - PySpark
# Regra da Bronze: guardar o dado COMO ELE CHEGOU, sem limpar nada.
# Só adicionamos a data de ingestão, para saber quando o dado entrou.

from pyspark.sql.functions import current_timestamp

# Caminho de entrada - trocar pelo seu volume / catálogo no Databricks
CAMINHO_ENTRADA = "/Volumes/workspace/farol/raw/operacoes_2026-12-01.csv"
CAMINHO_BRONZE = "/Volumes/workspace/farol/bronze/operacoes"

df_bronze = (
    spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv(CAMINHO_ENTRADA)
    .withColumn("data_ingestao", current_timestamp())
)

df_bronze.write.mode("overwrite").parquet(CAMINHO_BRONZE)

print(f"Linhas na Bronze: {df_bronze.count()}")
df_bronze.show(5)
