from lxml import html

#读取html文件
with open('resources/仙逆人物志.html', 'r', encoding='utf-8') as file:
    html_text = file.read()


    #解析html的文本，将html文本转换为可操作的对象0
    document = html.fromstring(html_text)    



    #解析表头 - xpath语法
    th_list = document.xpath('//table[@class="wikitable"]/thead/tr/th/text()')
    print(th_list)

    #解析表格中的数据 - xpath语法
    #获取第一行数据
    tr_list = document.xpath('//table[@class="wikitable"]/tbody/tr')
    for tr in tr_list:
        td_list = tr.xpath('./td/text()')
        print(td_list)


    #获取所有行数据
    td_list_all = document.xpath('//table[@class="wikitable"]/tbody/tr/td/text()')
    print(td_list_all)    

