import csv

with open("resources/02.csv","w",encoding="utf-8",newline="") as f:
    writer = csv.DictWriter(f,fieldnames=["姓名","年龄","性别","爱好"])
    writer.writeheader()
    writer.writerow({"姓名":"王林","年龄":"29","性别":"男","爱好":"Python，Java"})
    writer.writerow({"姓名":"红蝶","年龄":"18","性别":"女","爱好":"Java"})