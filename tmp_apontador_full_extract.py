import re
import base64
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
links = links[:30]

companies = []

def decode_redirect(href):
    if '/local/redirect/?url=' in href:
        qs = parse_qs(urlparse(href).query)
        url = qs.get('url')
        if not url:
            return None
        return unquote(url[0])
    return None

for idx, url in enumerate(links, start=1):
    print(f'\n[{idx}/{len(links)}] {url}')
    try:
        r = requests.get(url, headers=headers, timeout=30)
    except Exception as e:
        print('request failed', e)
        continue
    if r.status_code != 200:
        print('status', r.status_code)
        continue
    soup = BeautifulSoup(r.text, 'html.parser')
    name = None
    if soup.h1:
        name = soup.h1.get_text(strip=True)
    elif soup.title:
        name = soup.title.get_text(strip=True).split(' - ')[0]
    if name:
        name = re.sub(r'\s+', ' ', name).strip()
    phone = None
    website = None
    for a in soup.select('a'):
        href = a.get('href')
        if not href:
            continue
        text = a.get_text(' ', strip=True)
        if href.startswith('tel:') and not phone:
            phone = href.split(':', 1)[1]
            if phone.startswith('+'):
                phone = phone
        if href.startswith('/local/redirect/?url='):
            decoded = decode_redirect(href)
            if decoded and 'waze.com' not in decoded and 'apontador.com.br' not in decoded and 'facebook.com' not in decoded and 'instagram.com' not in decoded and 'linkedin.com' not in decoded:
                website = decoded
        elif href.startswith('http'):
            if 'waze.com' in href:
                if not website:
                    website = href
                continue
            if 'apontador.com.br' in href:
                continue
            if 'facebook.com' in href or 'instagram.com' in href or 'linkedin.com' in href or 'twitter.com' in href:
                continue
            if not website:
                website = href
    if not phone:
        text = soup.get_text(' ', separator=' ', strip=True)
        match = re.search(r'\+?55\s*\(?\d{2}\)?\s*9?\d{4}[\-\s]?\d{4}', text)
        if match:
            phone = match.group(0)
    if not website:
        text = soup.get_text(' ', separator=' ', strip=True)
        match = re.search(r'https?://[\w\-\.\/%&=\?]+', text)
        if match:
            found = match.group(0)
            if 'apontador.com.br' not in found and 'waze.com' not in found:
                website = found
    companies.append({'name': name, 'phone': phone, 'website': website, 'source_url': url})

print('\nRESULTS', len(companies))
for comp in companies:
    print(comp)
