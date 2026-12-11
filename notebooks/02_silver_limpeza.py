# 02 - Silver: limpeza e padronização
# Databricks notebook - PySpark
# Regra da Silver: aqui o dado fica CONFIÁVEL.
# O que fazemos:
#   1. tirar duplicados
#   2. tirar linhas com valor nulo
#   3. marcar valores fora de faixa (nivel < 0, por exemplo) como alerta
#   4. padronizar os textos (unidade e sensor em minúsculo, sem espaço)

from pyspark.sql.functions import col, lower, trim, when

CAMINHO_BRONZE = "/Volumes/workspace/farol/bronze/operacoes"
CAMINHO_SILVER = "/Volumes/workspace/farol/silver/operacoes"

df = spark.read.parquet(CAMINHO_BRONZE)

df_silver = (
    df
    .dropDuplicates()
    .filter(col("valor").isNotNull())
    .withColumn("unidade", lower(trim(col("unidade"))))
    .withColumn("sensor", lower(trim(col("sensor"))))
    .withColumn(
        "alerta",
        when(col("valor") < 0, "valor_negativo")
        .when((col("sensor") == "vazao") & (col("valor") == 0), "vazao_zero")
        .otherwise("ok"),
    )
)

df_silver.write.mode("overwrite").parquet(CAMINHO_SILVER)

print(f"Linhas na Silver: {df_silver.count()}")
print(f"Alertas: {df_silver.filter(col('alerta') != 'ok').count()}")
df_silver.show(5)
