import re
import requests
from bs4 import BeautifulSoup

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8'
}

candidates = [
    'https://www.apontador.com.br/local/search.html?q=logistica+sp',
    'https://www.apontador.com.br/local/search.html?q=transportadora+sp',
    'https://www.apontador.com.br/local/search.html?q=transportadora+log%C3%ADstica+sp',
    'https://www.apontador.com.br/local/search.html?q=logistica+sao+paulo',
    'https://www.apontador.com.br/local/search.html?q=transportadora+sao+paulo',
    'https://www.apontador.com.br/local/search.html?q=transportadora+log%C3%ADstica+s%C3%A3o+paulo',
    'https://www.guiamais.com.br/empresas/logistica',
    'https://www.guiamais.com.br/empresas/logistica/saopaulo',
    'https://www.guiamais.com.br/empresas/logistica/sao-paulo',
    'https://www.guiamais.com.br/empresas/logistica/sp',
    'https://www.guiamais.com.br/empresas/logistica/sao paulo',
    'https://www.telelistas.net?qs=logistica+sp',
    'https://www.telelistas.net/search?keyword=logistica&location=sao+paulo',
    'https://www.fone.com.br/busca/?q=logistica&cidade=sao+paulo',
    'https://www.fone.com.br/busca/?q=transportadora&cidade=sao+paulo',
]

for url in candidates:
    print('\n=== URL:', url)
    try:
        r = requests.get(url, headers=headers, timeout=25)
    except Exception as e:
        print('ERROR', e)
        continue
    print('status', r.status_code, 'len', len(r.text))
    html = r.text
    if r.status_code != 200:
        continue
    found = re.findall(r'href=["\']([^"\']+)["\']', html)
    print('href count', len(found))
    snippets = []
    for kw in ['transportadora', 'logística', 'logistica', 'telefone', 'contato', 'empresa', 'transportes', 'são paulo', 'sao paulo', 'logística sp', 'são paulo sp']:
        if kw.lower() in html.lower():
            print('FOUND keyword:', kw)
    # print some script data hints
    scripts = re.findall(r'<script[^>]*>(.*?)</script>', html, flags=re.S)
    print('script tags', len(scripts))
    # Check for JSON-LD
    jsonld = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, flags=re.S)
    print('jsonld count', len(jsonld))
    # identify possible company names in text near links
    txt = re.sub(r'\s+', ' ', html)
    match = re.findall(r'([A-Z][A-Za-zÀ-ú0-9&\- ]{5,100}?)\s*(?:-\s*|\|\s*|<br|</a|</h2|</h3)', txt)
    print('sample names', match[:20])
    print('---\n')
