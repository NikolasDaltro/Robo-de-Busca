import requests
from urllib.parse import urljoin, urlparse, parse_qs, unquote
from bs4 import BeautifulSoup

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
}
base = 'https://www.apontador.com.br'
search_url = base + '/local/search.html?q=transportadora+log%C3%ADstica+sp'

r = requests.get(search_url, headers=headers, timeout=30)
if r.status_code != 200:
    raise SystemExit('search page failed')

soup = BeautifulSoup(r.text, 'html.parser')
links = []
for a in soup.select('a[href^="/local/sp/sao_paulo/"]'):
    href = a['href']
    if '/local/sp/sao_paulo/' in href and href.count('/') >= 4:
        links.append(urljoin(base, href))
links = list(dict.fromkeys(links))[:20]

for url in links:
    print('\n===', url)
    r = requests.get(url, headers=headers, timeout=30)
    print('status', r.status_code)
    if r.status_code != 200:
        continue
    soup = BeautifulSoup(r.text, 'html.parser')
    name = soup.h1.get_text(strip=True) if soup.h1 else None
    print('name', name)
    for a in soup.select('a'):
        href = a.get('href')
        if not href:
            continue
        text = a.get_text(' ', strip=True)
        if 'site' in text.lower() or href.startswith('tel:') or '/local/redirect/?url=' in href or 'waze.com' in href:
            print('  text=', repr(text), 'href=', href)
    # print possible phone from text if no tel anchor
    text = soup.get_text(' ', strip=True)
    import re
    if not any(a.get('href','').startswith('tel:') for a in soup.select('a')):
        match = re.search(r'\+?55\s*\(?\d{2}\)?\s*9?\d{4}[\-\s]?\d{4}', text)
        if match:
            print('  phone-from-text=', match.group(0))
