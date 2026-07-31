from __future__ import annotations

import requests

from .config import DEFAULT_HEADERS, PAGESPEED_API_KEY, PAGESPEED_API_URL


def evaluate_security(url: str) -> str:
    """Avalia se o site usa HTTPS de forma segura."""
    if not url:
        return "Sem Site"
    if url.startswith("https://"):
        return "SSL Ativo"
    if url.startswith("http://"):
        return "Sem SSL / Inseguro"
    return "Sem SSL / Inseguro"


def get_pagespeed_score(url: str) -> int | None:
    """Consulta a API pública do Google PageSpeed Insights."""
    if not url or PAGESPEED_API_KEY == "SUA_CHAVE_AQUI":
        return None

    params = {
        "url": url,
        "strategy": "mobile",
        "key": PAGESPEED_API_KEY,
    }
    try:
        response = requests.get(
            PAGESPEED_API_URL,
            params=params,
            timeout=5,
            headers=DEFAULT_HEADERS,
        )
        response.raise_for_status()
        payload = response.json()
        return int(payload.get("lighthouseResult", {}).get("categories", {}).get("performance", {}).get("score", 0) * 100)
    except (requests.exceptions.RequestException, ValueError, KeyError):
        return None
