from __future__ import annotations

from argparse import ArgumentParser
from pathlib import Path
from typing import Any, Dict, List

from lead_intelligence.data_extraction import load_companies
from lead_intelligence.domain_validation import classify_url_status, normalize_url
from lead_intelligence.reporting import build_sales_pitch, export_report
from lead_intelligence.technical_analysis import evaluate_security, get_pagespeed_score


def analyze_leads(
    seed_data: List[Dict[str, Any]] | None = None,
    csv_path: str | None = None,
) -> List[Dict[str, Any]]:
    """Executa o pipeline completo de análise comercial."""
    companies = load_companies(seed_data, csv_path=csv_path)
    analyzed: List[Dict[str, Any]] = []

    for company in companies:
        website = company.get("Website Informado", "") or ""
        normalized = normalize_url(website)
        status = classify_url_status(normalized)

        security = "Sem Site"
        performance = None

        if status == "Site Ativo":
            security = evaluate_security(normalized)
            performance = get_pagespeed_score(normalized)

        pitch = build_sales_pitch(status, security, performance)
        analyzed.append(
            {
                "Empresa": company.get("Empresa", ""),
                "Telefone": company.get("Telefone", ""),
                "Website Atual": normalized,
                "Status do Site": status,
                "Nota de Performance": performance if performance is not None else "N/A",
                "Alerta de Segurança": security,
                "Pitch de Vendas Recomendado": pitch,
            }
        )

    return analyzed


def main() -> None:
    """Função principal do projeto."""
    parser = ArgumentParser(description="Analisa leads e gera relatórios de presença digital.")
    parser.add_argument(
        "--companies-csv",
        dest="companies_csv",
        help="Caminho para um CSV de empresas com colunas Empresa, Cidade/Estado, Telefone e Website Informado.",
        default=None,
    )
    args = parser.parse_args()

    leads = analyze_leads(csv_path=args.companies_csv)
    excel_path, csv_path, html_path = export_report(leads)
    print(f"Relatório gerado em: {excel_path}")
    print(f"Relatório gerado em: {csv_path}")
    print(f"Relatório web gerado em: {html_path}")


if __name__ == "__main__":
    main()
