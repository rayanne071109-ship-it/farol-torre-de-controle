# 03 - Gold: indicadores prontos para decisão
# Databricks notebook - PySpark
# Regra da Gold: só indicador agregado, pronto para dashboard.
# Ninguém lê linha por linha aqui - lê média, contagem e alerta por dia e por unidade.

from pyspark.sql.functions import col, avg, count, to_date, when

CAMINHO_SILVER = "/Volumes/workspace/farol/silver/operacoes"
CAMINHO_GOLD = "/Volumes/workspace/farol/gold/indicadores_diarios"

df = spark.read.parquet(CAMINHO_SILVER)

df_gold = (
    df
    .withColumn("data", to_date(col("data_hora")))
    .groupBy("data", "unidade", "sensor")
    .agg(
        avg("valor").alias("valor_medio"),
        count("*").alias("qtd_leituras"),
        count(when(col("alerta") != "ok", True)).alias("qtd_alertas"),
    )
)

df_gold.write.mode("overwrite").parquet(CAMINHO_GOLD)

print(f"Linhas na Gold: {df_gold.count()}")
df_gold.show()
