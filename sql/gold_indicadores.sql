-- Gold: indicadores diários por unidade e sensor
-- Mesma agregação do notebook 03, em SQL (Databricks / Spark SQL)

SELECT
  DATE(data_hora) AS data,
  unidade,
  sensor,
  AVG(valor) AS valor_medio,
  COUNT(*) AS qtd_leituras,
  SUM(CASE WHEN alerta <> 'ok' THEN 1 ELSE 0 END) AS qtd_alertas
FROM silver.operacoes
GROUP BY DATE(data_hora), unidade, sensor
ORDER BY data, unidade, sensor;
