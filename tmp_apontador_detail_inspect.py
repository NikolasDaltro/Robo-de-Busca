import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
}
url = 'https://www.apontador.com.br/local/sp/sao_paulo/servicos_de_transporte/C401205948565U5651/ms_transportes_e_logisticas.html'
print('URL', url)
r = requests.get(url, headers=headers, timeout=30)
print('status', r.status_code)
html = r.text
soup = BeautifulSoup(html, 'html.parser')
print('TITLE', soup.title.string if soup.title else None)

for a in soup.select('a'):
    href = a.get('href')
    if not href:
        continue
    if href.startswith('http'):
        print('A:', href, 'text=', a.get_text(strip=True), 'target=', a.get('target'))

print('---- visible text snippets ----')
for sel in ['.local__name', '.local__info', '.local__resume', '.local__details', '.local-details']:
    nodes = soup.select(sel)
    if nodes:
        print('selector', sel, 'count', len(nodes))
        for n in nodes[:5]:
            print(n.get_text(' | ', strip=True))
