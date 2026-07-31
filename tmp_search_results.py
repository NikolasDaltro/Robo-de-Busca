import requests
from bs4 import BeautifulSoup

queries = [
    'empresas de logística São Paulo telefone site',
    'empresas de logística São Paulo',
    'transportadora São Paulo telefone',
    'logística São Paulo empresas grandes',
]
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
}

lines = []
for query in queries:
    lines.append(f'QUERY: {query}')
    resp = requests.get('https://www.bing.com/search', headers=headers, params={'q': query}, timeout=20)
    lines.append(f'status {resp.status_code}')
    soup = BeautifulSoup(resp.text, 'html.parser')
    for i, li in enumerate(soup.select('li.b_algo')[:20], 1):
        h2 = li.find('h2')
        if not h2:
            continue
        a = h2.find('a')
        href = a['href'] if a and a.has_attr('href') else ''
        title = a.get_text(strip=True) if a else h2.get_text(strip=True)
        snippet = ' '.join(p.get_text(' ', strip=True) for p in li.select('p'))
        lines.append(f'{i}. {title}')
        lines.append(href)
        if snippet:
            lines.append(snippet)
    lines.append('---')

with open('tmp_search_results.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('done', len(lines))
