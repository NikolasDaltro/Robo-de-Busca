import requests
import re

url = 'https://www.bing.com/search'
params = {'q': 'empresas de logística São Paulo site:com.br'}
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
}
resp = requests.get(url, headers=headers, params=params, timeout=20)
text = resp.text
links = re.findall(r'href="(https?://[^"]+)"', text)
seen = set()
results = []
for link in links:
    if 'microsofttranslator' in link or 'bing.com' in link:
        continue
    if link in seen:
        continue
    seen.add(link)
    results.append(link)
    if len(results) >= 40:
        break
for link in results:
    print(link)
print('count', len(results))
