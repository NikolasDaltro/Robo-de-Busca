from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List

import pandas as pd

DEFAULT_COMPANIES_CSV = Path("data") / "companies.csv"


def _sample_companies() -> List[Dict[str, Any]]:
    city_states = [
        "São Paulo/SP",
        "Rio de Janeiro/RJ",
        "Belo Horizonte/MG",
        "Porto Alegre/RS",
        "Curitiba/PR",
        "Salvador/BA",
        "Fortaleza/CE",
        "Recife/PE",
        "Brasília/DF",
        "Florianópolis/SC",
    ]

    industries = [
        "Tecnologia",
        "Consultoria",
        "Logística",
        "Saúde",
        "Indústria",
        "Retail",
        "Construção",
        "Educação",
        "Agronegócio",
        "Financeira",
    ]

    companies: List[Dict[str, Any]] = []

    for index in range(1, 101):
        industry = industries[(index - 1) % len(industries)]
        city_state = city_states[(index - 1) % len(city_states)]
        website_suffix = f"empresa{index:03d}.com.br"

        if index % 7 == 0:
            website = ""
        elif index % 5 == 0:
            website = f"http://www.{website_suffix}"
        elif index % 3 == 0:
            website = f"https://www.{website_suffix}"
        else:
            website = website_suffix

        companies.append(
            {
                "Empresa": f"{industry} {index:03d}",
                "Cidade/Estado": city_state,
                "Telefone": f"+55 11 9{index:03d}-0000",
                "Website Informado": website,
            }
        )

    return companies


def load_companies(
    seed_data: List[Dict[str, Any]] | None = None,
    csv_path: str | None = None,
) -> List[Dict[str, Any]]:
    """Retorna uma lista de empresas para análise.

    Se seed_data for fornecido, usa os valores informados. Se um arquivo CSV
    existir ou for informado, carrega os dados reais desse arquivo.
    Caso contrário, carrega uma lista de exemplo.
    """
    if seed_data is not None:
        return seed_data

    if csv_path is None:
        csv_path = str(DEFAULT_COMPANIES_CSV)

    csv_file = Path(csv_path)
    if csv_file.exists():
        df = pd.read_csv(csv_file)
        required_columns = {"Empresa", "Cidade/Estado", "Telefone", "Website Informado"}
        if not required_columns.issubset(df.columns):
            raise ValueError(
                f"O arquivo CSV deve conter as colunas: {', '.join(sorted(required_columns))}."
            )
        return df.to_dict(orient="records")

    return _sample_companies()
