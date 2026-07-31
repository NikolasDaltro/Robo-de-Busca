import requests
from bs4 import BeautifulSoup

url = 'https://www.bing.com/search?q=empresas+de+logistica+sao+paulo'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
}
resp = requests.get(url, headers=headers, timeout=20)
print('status', resp.status_code)
html = resp.text
print('len', len(html))
print('count b_algo', html.count('b_algo'))
start = html.find('b_algo')
print('first b_algo start', start)
print('snippet', html[start:start+1500])
PY_end = 'done'
print(PY_end)
