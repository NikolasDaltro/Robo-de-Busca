import requests
from bs4 import BeautifulSoup

queries = [
    'empresas de logística São Paulo site',
    'empresas de logística São Paulo telefone',
    'transportadora São Paulo telefone site',
    'logística São Paulo empresas grandes',
]
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
}

for query in queries:
    print('QUERY:', query)
    resp = requests.get('https://www.bing.com/search', headers=headers, params={'q': query}, timeout=20)
    print('status', resp.status_code)
    soup = BeautifulSoup(resp.text, 'html.parser')
    results = []
    for li in soup.select('li.b_algo'):
        h2 = li.find('h2')
        if not h2:
            continue
        a = h2.find('a')
        href = a['href'] if a and a.has_attr('href') else None
        snippet = ' '.join(p.get_text(' ', strip=True) for p in li.select('p'))
        if href:
            results.append((h2.get_text(strip=True), href, snippet))
    for i, (title, href, snippet) in enumerate(results[:15], 1):
        print(i, title)
        print(href)
        print(snippet[:200])
    print('---')
