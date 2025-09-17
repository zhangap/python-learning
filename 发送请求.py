import requests


# result = requests.get("http://www.python.org")
#
# print(result.status_code)
# print(result.text)


# 带参数的请求
result2 = requests.get('https://www.douban.com/search', params={'q': 'python', 'cat': '1001'})
print(result2.url)