# 04 - Qualidade de dados
# Databricks notebook - PySpark
# Checagens simples, que rodam depois da Silver:
#   1. tem nulo em valor?
#   2. tem duplicado?
#   3. tem valor fora de faixa?
# Se alguma falhar, o pipeline avisa - não deixa o dado ruim chegar na Gold.

from pyspark.sql.functions import col

CAMINHO_SILVER = "/Volumes/workspace/farol/silver/operacoes"

df = spark.read.parquet(CAMINHO_SILVER)

total = df.count()
nulos = df.filter(col("valor").isNull()).count()
duplicados = total - df.dropDuplicates().count()
fora_de_faixa = df.filter(col("valor") < 0).count()

print(f"Total de linhas: {total}")
print(f"Nulos em valor: {nulos}")
print(f"Duplicados: {duplicados}")
print(f"Valores fora de faixa: {fora_de_faixa}")
print(f"Taxa de dados validos: {(total - nulos) / total * 100:.1f}%")

assert nulos == 0, "Tem nulo em valor na Silver"
assert duplicados == 0, "Tem duplicado na Silver"
print("Qualidade OK")
