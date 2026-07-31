import re
import requests
from bs4 import BeautifulSoup

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
}
url = 'https://www.apontador.com.br/local/search.html?q=transportadora+log%C3%ADstica+sp'
print(url)
r = requests.get(url, headers=headers, timeout=30)
print('status', r.status_code)
html = r.text
soup = BeautifulSoup(html, 'html.parser')
print('title', soup.title.string if soup.title else None)

# find possible search result containers
for cls in ['lista', 'local__info', 'local-item', 'local', 'local-details', 'place', 'result', 'card']:
    found = soup.select(f'.{cls}')
    if found:
        print('selector', cls, 'count', len(found))
        for node in found[:3]:
            print(node.prettify()[:800])
            print('---')

# inspect script tags for JSON state
for script in soup.find_all('script'):
    text = script.string
    if not text:
        continue
    if 'window.' in text or '__INITIAL' in text or 'searchResults' in text or 'local' in text.lower():
        print('SCRIPT LEN', len(text), 'prefix', text[:200])
        break

# search for keywords around possible names
for m in re.finditer(r'>([^<]{5,80})<', html):
    txt = m.group(1).strip()
    if any(k in txt.lower() for k in ['transportadora', 'logística', 'logistica', 'transportes', 'frete']):
        print('MATCH', txt)
        break

# try direct regex pattern for company url segments
urls = re.findall(r'href=["\"]/local/[^"\"]+', html)
print('found direct local urls', len(urls))
for u in urls[:20]:
    print(u)
