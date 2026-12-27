from lxml import html

#读取html文件
with open('resources/仙逆人物志.html', 'r', encoding='utf-8') as file:
    html_text = file.read()


    #解析html的文本，将html文本转换为可操作的对象0
    document = html.fromstring(html_text)    



    #解析表头 - xpath语法
    th_list = document.xpath('//table[@class="wikitable"]/thead/tr/th/text()')
    print(th_list)


    td_list = document.xpath('//table[@class="wikitable"]/tbody/tr/td/text()')
    print(td_list)

    p_list = document.xpath('//p[@class]/text()')
    print(p_list)

    p_list = document.xpath('//p[@class="xn"]/text()')
    print(p_list)

    th_list = document.xpath('//table[@class="wikitable"]/thead/tr/*/text()')
    print(th_list)