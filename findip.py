import requests
from lxml import etree

target=input("输入要查询的网站:")
url=f'https://seo.chinaz.com/{target}'
response=requests.get(url=url)
html=etree.HTML(response.content)
try:
    ip=html.xpath('//i[@class="color-63"]/a/@href')
    print(f"IP:{ip[0][25:]}")
    time=html.xpath('//i[@class="color-63"]/text()')
    print(f"域名年龄:{time[2][38:]}")
except:
    print("未找到数据")