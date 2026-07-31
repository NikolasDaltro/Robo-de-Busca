import re
import json
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
}

sources = [
    'https://www.apontador.com.br/empresas/logistica-sp',
    'https://www.telelistas.net/logistica+sp',
    'https://www.guiamais.com.br/empresas/logistica/sp',
    'https://www.fone.com.br/sp/logistica',
    'https://www.yellowpages.com.br/busca/logistica+sp',
    'https://www.buscape.com.br/c/transportes-e-logistica/sao-paulo-sp/',
]

for url in sources:
    print('\n=== FETCH', url)
    try:
        r = requests.get(url, headers=headers, timeout=25)
    except Exception as e:
        print('ERROR', e)
        continue
    print('status', r.status_code, 'len', len(r.text))
    if r.status_code != 200:
        print('skipping due to status', r.status_code)
        continue
    html = r.text
    soup = BeautifulSoup(html, 'html.parser')

    # try to extract anchors and phone numbers from visible HTML
    for a in soup.select('a')[:20]:
        print('a', a.get_text(strip=True)[:80], '->', a.get('href'))
    print('---')

    # look for schema.org JSON-LD
    jsonld = []
    for script in soup.find_all('script', type='application/ld+json'):
        text = script.string
        if not text:
            continue
        try:
            data = json.loads(text)
        except Exception:
            text = re.sub(r'\s+',' ', text)
            try:
                data = json.loads(text)
            except Exception as e:
                print('jsonld parse failed', e)
                continue
        jsonld.append(data)
    if jsonld:
        print('FOUND JSON-LD entries:', len(jsonld))
        print(json.dumps(jsonld[:2], indent=2, ensure_ascii=False)[:2000])

    # pattern-based phone extraction for sample text
    phones = set(re.findall(r'\(?\d{2}\)?\s?9?\d{4}[\-\s]?\d{4}', html))
    print('phones sample', list(phones)[:10])

    # find company containers by common class
    for selector in ['.company', '.listing', '.result', '.item', '.business', '.entry', '.sectionCard']:
        found = soup.select(selector)
        if found:
            print('found', len(found), 'nodes for selector', selector)
            for node in found[:5]:
                text = node.get_text(' | ', strip=True)
                print('NODE:', text[:250])
            break

    # try to find title-like nodes
    titles = [tag.get_text(strip=True) for tag in soup.select('h2, h3, .name, .empresa, .business-name, .provider-name')][:15]
    print('titles sample', titles)

    # print first 300 chars of HTML for clues
    print('HTML snippet:', html[:800])
