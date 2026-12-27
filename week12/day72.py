import requests
from lxml import html


#定义url

target_url = "https//www.tiobe.com/tiobe-index/"

response = requests.get(target_url)

#输出数据到控制台
document = html.fromstring(requests.text)

#解析数据
th_list = document.xpath("//table[@id='top20']/thead/tr/th/text()")
print(th_list)

tr_list = document.xpath("//table[@id='top20']/tbody/tr/td/text()")
for tr in tr_list:
    td_list = tr.xpath("./td/text()")

    print(td_list)

