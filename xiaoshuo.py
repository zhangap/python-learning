import requests

from lxml import etree

url = 'https://dl.131437.xyz/book/douluodalu5/2539245.html'

headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'
}

resp = requests.get(url, headers=headers)
# 设置编码
resp.encoding = 'utf-8'
#响应信息
# print(resp.text)
result = etree.HTML(resp.text)
info = ''.join(result.xpath('//div[@class="m-post"]/p/text()'))
title = result.xpath('//h1/text()')[0]

# print('title', title)
# print(info)

# 写入文件

with open('斗罗星.txt', 'w', encoding='utf-8') as f:
    f.write(title  + '\n\n' + info + '\n\n')