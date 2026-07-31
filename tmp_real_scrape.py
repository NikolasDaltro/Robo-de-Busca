import requests
from bs4 import BeautifulSoup

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
}
urls = [
    'https://www.guiamais.com.br/empresas/logistica/sp',
    'https://www.guiamais.com.br/empresas/logistica/sao-paulo',
    'https://www.apontador.com.br/empresas/logistica-sp',
    'https://www.fone.com.br/sp/logistica',
    'https://www.buscape.com.br/c/transportes-e-logistica/sao-paulo-sp/',
    'https://www.linkedin.com/search/results/companies/?keywords=log%C3%ADstica%20s%C3%A3o%20paulo',
]
for url in urls:
    print('URL', url)
    try:
        r = requests.get(url, headers=headers, timeout=20)
        print('status', r.status_code, 'len', len(r.text))
        snippet = r.text[:1200]
        print(snippet)
        print('-----')
    except Exception as e:
        print('ERROR', e)
        print('-----')
