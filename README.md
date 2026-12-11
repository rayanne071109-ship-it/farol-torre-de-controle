# Projeto Farol / Torre de Controle — Databricks

Torre de controle de operações: ingestão, transformação e organização de dados de telemetria em arquitetura Lakehouse (Medallion) no Databricks.

**O problema:** dados operacionais chegam de várias fontes (sensores / SCADA, planilhas, sistemas) em formatos diferentes, com falhas, valores fora de faixa e duplicados. Sem organização, ninguém confia no indicador.

**O que este projeto faz:** recebe os dados brutos, limpa e padroniza, e entrega tabelas prontas para decisão, com alertas de operação.

## Arquitetura Medallion

```
Fonte (CSV / sensores)
      |
      v
BRONZE  -> dados brutos, como chegaram, só com data de ingestão
      |
      v
SILVER  -> dados limpos: tipos certos, sem duplicados, sem nulos críticos,
           valores fora de faixa marcados
      |
      v
GOLD    -> indicadores prontos para dashboard:
           - média de nível / vazão / pressão por unidade e por dia
           - quantidade de alertas por unidade
           - taxa de dados válidos
```

## Tecnologias

- Databricks, PySpark, SQL, Python
- Arquitetura Lakehouse Medallion: Bronze, Silver, Gold
- Qualidade de dados: checagem de nulos, duplicados e faixa válida

## Estrutura

```
farol-torre-de-controle/
├── README.md
├── data/
│   └── raw/
│       └── operacoes_2026-12-01.csv   # dados de exemplo (telemetria)
├── notebooks/
│   ├── 01_bronze_ingestao.py          # Bronze: lê o CSV e grava como chegou
│   ├── 02_silver_limpeza.py           # Silver: limpa, padroniza e marca alertas
│   ├── 03_gold_indicadores.py         # Gold: agrega por unidade e por dia
│   └── 04_qualidade_dados.py          # Checagens de qualidade
├── sql/
│   └── gold_indicadores.sql           # Mesmas agregações Gold, em SQL
├── run_local.py                       # Versão local em pandas, sem Databricks
└── requirements.txt
```

## Como rodar no Databricks

1. Crie um repositório no GitHub com o nome `farol-torre-de-controle` e suba estes arquivos.
2. No Databricks, importe os notebooks da pasta `notebooks/` (ou clone o repositório).
3. Rode na ordem: `01` → `02` → `03` → `04`.
4. Ajuste os caminhos no início de cada notebook para o seu volume / catálogo, por exemplo `/Volumes/workspace/farol/bronze`.

## Como rodar sem Databricks (para testar)

```bash
pip install -r requirements.txt
python run_local.py
```

Ele lê `data/raw/operacoes_2026-12-01.csv`, faz Bronze → Silver → Gold com pandas e imprime os indicadores.

## Dados de exemplo

`data/raw/operacoes_2026-12-01.csv` — telemetria operacional de 3 unidades, 1 dia, com alguns problemas de propósito para a Silver limpar:

| coluna | o que é |
|---|---|
| `data_hora` | quando a leitura foi feita |
| `unidade` | ETA-01, ETA-02, ETA-03 |
| `sensor` | nivel, vazao, pressao |
| `valor` | leitura do sensor |
| `status_equipamento` | operando, manutencao, falha |

Problemas no arquivo de exemplo: 1 linha duplicada, 1 valor nulo, 1 valor fora de faixa (nível negativo). A Silver remove / marca cada um deles, e a 04 registra o que foi feito.

## O que eu aprendi / próximos passos

- Organizar dados em Bronze / Silver / Gold deixa claro o que é bruto, o que é confiável e o que é indicador.
- Qualidade de dados não é um passo extra: é parte do pipeline (nulos, duplicados, faixa).
- Próximos passos: agendar a ingestão com Airflow, e exibir a Gold em dashboard (Streamlit / Power BI / Grafana).

## Autora

Rayanne da Silva Rosa Fernandes — Engenheira de Dados Júnior
LinkedIn: linkedin.com/in/rayannerosacloud — GitHub: github.com/rayanne071109-ship-it
