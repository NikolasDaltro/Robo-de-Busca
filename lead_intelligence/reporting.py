from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List

import pandas as pd


def build_sales_pitch(status: str, security: str, performance: int | None) -> str:
    """Gera um pitch comercial curto com base nos problemas detectados."""
    if status != "Site Ativo":
        return "Oferta de modernização digital e presença online para recuperar a imagem da empresa."

    if security == "Sem SSL / Inseguro":
        return "Proposta de migração para HTTPS e reforço de segurança digital."

    if performance is not None and performance < 60:
        return "Proposta de otimização de velocidade e performance para melhorar conversões."

    return "Oferta de modernização de presença digital e aumento de captação comercial."


def export_report(leads: List[Dict[str, Any]], output_dir: str = "output") -> tuple[Path, Path, Path]:
    """Exporta os leads para Excel, CSV e HTML em um diretório de saída."""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    df = pd.DataFrame(leads)
    excel_path = output_path / "leads_report.xlsx"
    csv_path = output_path / "leads_report.csv"
    html_path = output_path / "leads_report.html"

    df.to_excel(excel_path, index=False)
    df.to_csv(csv_path, index=False)

    html_table = df.to_html(index=False, escape=False)
    html_content = f"""<!DOCTYPE html>
<html lang=\"pt-BR\">
<head>
    <meta charset=\"UTF-8\">
    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
    <title>Relatório de Leads</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 24px; background: #f8f9fb; color: #222; }}
        h1 {{ margin-bottom: 18px; }}
        table {{ border-collapse: collapse; width: 100%; background: white; box-shadow: 0 2px 8px rgba(0,0,0,0.08); }}
        th, td {{ border: 1px solid #d6d8db; padding: 10px; text-align: left; }}
        th {{ background: #f1f3f5; }}
        tr:nth-child(even) {{ background: #fafbfc; }}
    </style>
</head>
<body>
    <h1>Relatório de Leads</h1>
    <p>Mostrando {len(leads)} empresas com status, segurança, pontuação de performance e pitch sugerido.</p>
    {html_table}
</body>
</html>"""

    html_path.write_text(html_content, encoding="utf-8")

    return excel_path, csv_path, html_path
