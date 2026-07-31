import requests
from bs4 import BeautifulSoup

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
}

search_urls = [
    'https://www.bing.com/search?q=transportadora+log%C3%ADstica+s%C3%A3o+paulo',
    'https://www.bing.com/search?q=log%C3%ADstica+s%C3%A3o+paulo+empresas',
    'https://duckduckgo.com/html?q=transportadora+log%C3%ADstica+s%C3%A3o+paulo',
    'https://duckduckgo.com/html?q=log%C3%ADstica+s%C3%A3o+paulo+empresas',
]

for url in search_urls:
    print('\n=== FETCH', url)
    try:
        r = requests.get(url, headers=headers, timeout=25)
    except Exception as e:
        print('ERROR', e)
        continue
    print('status', r.status_code, 'len', len(r.text))
    soup = BeautifulSoup(r.text, 'html.parser')
    links = []
    for a in soup.select('a'):
        href = a.get('href')
        text = a.get_text(' ', strip=True)
        if not href or not text:
            continue
        links.append((text, href))
    print('found links', len(links))
    for text, href in links[:50]:
        print('LINK:', text, '->', href)
    print('---')
