with open("csv_data/01.csv","w",encoding="utf-8") as f:
    f.write("姓名,年龄,性别,爱好\n")#写入式
    f.write("小王,18,男,'football,Java'\n")
    f.write("小李,18,女,Python\n")
    f.write("小张,18,男,C++\n")
    f.write("小王,20,男,Go\n")


with open("csv_data/01.csv","w",encoding="utf-8") as f:
    for line in f:
        print(line.split())







