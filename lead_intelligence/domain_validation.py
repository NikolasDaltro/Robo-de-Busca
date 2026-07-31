from __future__ import annotations

import re
from typing import Optional

import requests

from .config import DEFAULT_HEADERS, REQUEST_TIMEOUT_SECONDS


def normalize_url(url: str) -> str:
    """Limpa e normaliza a URL informada."""
    if not url or not isinstance(url, str):
        return ""

    cleaned = url.strip()
    if not cleaned:
        return ""
    if re.match(r"^https?://", cleaned, re.IGNORECASE):
        return cleaned
    return f"https://{cleaned}"


def classify_url_status(url: str) -> str:
    """Classifica o status do site com base na URL informada."""
    if not url or not isinstance(url, str):
        return "Sem Site"

    normalized = normalize_url(url)
    try:
        response = requests.get(
            normalized,
            timeout=REQUEST_TIMEOUT_SECONDS,
            headers=DEFAULT_HEADERS,
            allow_redirects=True,
        )
        if response.status_code == 200:
            return "Site Ativo"
        return f"Link Quebrado/Erro HTTP {response.status_code}"
    except requests.exceptions.RequestException:
        return "Link Quebrado/Erro HTTP"
