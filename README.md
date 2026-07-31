# Lead Intelligence Project

Sistema modular em Python para identificar empresas que podem precisar de apoio comercial com base em problemas de presença digital, segurança e desempenho.

## Instalação

```bash
pip install -r requirements.txt
```

## Configuração da API do PageSpeed

Informe sua chave da API Google PageSpeed no arquivo [lead_intelligence/config.py](lead_intelligence/config.py) ou defina a variável de ambiente `PAGESPEED_API_KEY`.

## Execução

```bash
python main.py
```

Para usar empresas reais, crie um arquivo CSV em `data/companies.csv` com as colunas:
- `Empresa`
- `Cidade/Estado`
- `Telefone`
- `Website Informado`

Em seguida execute:

```bash
python main.py --companies-csv data/companies.csv
```

O script gera um arquivo Excel em `output/leads_report.xlsx`, um CSV em `output/leads_report.csv` e uma página web em `output/leads_report.html`.
