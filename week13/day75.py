import requests
import csv
from lxml import html


#常量
TMDB_BASE_URL = "https://www.themoviedb.org"
TMDB_TOP_URL = "https://www.themoviedb.org/movie/top-rated"

def main():
    #1.发送请求，获取高分电影榜单数据
    response = requests.get(TMDB_TOP_URL,timeout=60)


    #2.解析数据，获取电影列表
    document = html.fromstring(respomse.text)
    document.xpath("//*[@id]='page_1'/div[1]")

    #3.遍历电影列表，获取电影详情


    #4.保存数据，保存为csv文件




if __name__ == '__main__':
    main()