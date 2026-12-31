sample =[
    {'id':'p01','name':'May tinh','price':150000},
    {'id':'p02','name':'tu lanh','price':80000},
    {'id':'p03','name':'quat','price':30000},
    {'id':'p04','name':'May suoi','price':50000},
    {'id':'p05','name':'dien thoai','price':100000}
]
print('su dung thu vien co san cua python')
result = sorted(sample,key=lambda p : (p['name'],-p['price']))
for i in result:
    print(i['id'],i['name'],i['price'])