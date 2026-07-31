import requests
from bs4 import BeautifulSoup

query = 'empresas de logística São Paulo telefone site'
url = 'https://www.bing.com/search'
headers = {'User-Agent': 'Mozilla/5.0'}
params = {'q': query}
resp = requests.get(url, headers=headers, params=params, timeout=20)
print('status', resp.status_code)
print('len', len(resp.text))

soup = BeautifulSoup(resp.text, 'html.parser')
results = []
for h2 in soup.select('li.b_algo h2'):
    a = h2.find('a')
    if a and a.get('href'):
        results.append((h2.get_text(strip=True), a['href']))
for i, (title, href) in enumerate(results[:20], 1):
    print(i, title)
    print(href)
