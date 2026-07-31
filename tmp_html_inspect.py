import requests

url = 'https://www.bing.com/search?q=empresas+de+logistica+sao+paulo'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
}
resp = requests.get(url, headers=headers, timeout=20)
html = resp.text
print('status', resp.status_code)
print('len', len(html))
for txt in ['b_algo', 'b_entityTitle', 'b_subModule', 'b_vList', 'b_title', 'href="http']:
    print(txt, html.count(txt))
print('--- first 10 a tags ---')
idx = 0
for i in range(10):
    idx = html.find('<a ', idx)
    if idx < 0:
        break
    end = html.find('>', idx)
    print(html[idx:end+1])
    idx = end + 1
