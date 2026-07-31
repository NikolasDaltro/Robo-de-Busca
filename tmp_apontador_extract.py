import re
import requests
from urllib.parse import urljoin
from bs4 import BeautifulSoup

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
}
base = 'https://www.apontador.com.br'
search_url = base + '/local/search.html?q=transportadora+log%C3%ADstica+sp'

print('Fetching search list...')
r = requests.get(search_url, headers=headers, timeout=30)
print('search status', r.status_code)
if r.status_code != 200:
    raise SystemExit('search page failed')

soup = BeautifulSoup(r.text, 'html.parser')
links = []
for a in soup.select('a[href^="/local/sp/sao_paulo/"]'):
    href = a['href']
    if '/local/sp/sao_paulo/' in href and href.count('/') >= 4:
        full = urljoin(base, href)
        links.append(full)
links = list(dict.fromkeys(links))
print('found links', len(links))
links = links[:20]

def parse_company(url):
    print('\nCompany URL:', url)
    r = requests.get(url, headers=headers, timeout=30)
    print('status', r.status_code)
    if r.status_code != 200:
        return None
    soup = BeautifulSoup(r.text, 'html.parser')
    name = None
    phone = None
    website = None
    # common detail selectors
    h1 = soup.find('h1')
    if h1:
        name = h1.get_text(strip=True)
    # phone / contact
    phone_sel = soup.select_one('a[href^="tel:"]')
    if phone_sel:
        phone = phone_sel.get_text(strip=True)
    # website
    site_sel = soup.select_one('a[href^="http"][target="_blank"]')
    if site_sel and 'apontador.com.br' not in site_sel['href']:
        website = site_sel['href']
    if not website:
        # fallback: look for website label text nearby
        for a in soup.select('a[href^="http"]'):
            href = a['href']
            if 'facebook.com' in href or 'instagram.com' in href or 'linkedin.com' in href:
                continue
            if 'apontador.com.br' in href:
                continue
            website = href
            break
    # fallback phone from text patterns
    if not phone:
        txt = soup.get_text(' ', strip=True)
        match = re.search(r'\(?\d{2}\)?\s?9?\d{4}[\-\s]?\d{4}', txt)
        if match:
            phone = match.group(0)
    return {'name': name, 'phone': phone, 'website': website, 'url': url}

results = []
for link in links:
    data = parse_company(link)
    if data:
        results.append(data)

print('\nRESULTS', len(results))
for item in results:
    print(item)
