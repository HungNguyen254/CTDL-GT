"""
Sắp xếp danh sách sản phẩm tăng dần theo tên sản phẩm
nếu tên trùng nhau thì sắp xếp giảm dần theo giá
sắp xếp theo thuật toán merge sort
"""
sample =[
    {'id':'p01','name':'May tinh','price':150000},
    {'id':'p02','name':'tu lanh','price':80000},
    {'id':'p03','name':'quat','price':30000},
    {'id':'p04','name':'May suoi','price':50000},
    {'id':'p05','name':'dien thoai','price':100000}
]
def compare_product(p1,p2):
    if p1['name'] != p2['name']:
        return p1['name'] < p2['name']
    else:
        return p1['price'] > p2['price']
def merge(left,right):
    result = []
    i = j = 0
    while i<len(left) and j< len(right):
        if compare_product(left[i],right[j]):
            result.append(left[i])
            i+= 1
        else:
            result.append(right[j])
            j+=1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
def merger_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a)//2
    left = merger_sort(a[:mid])
    right = merger_sort(a[mid:])
    return merge(left,right)
result = merger_sort(sample)
print('danh sach sap xep giam dan theo ten(neu ten trung thi xep theo gia)')
for i in result:
    print(i['id'],i['name'],i['price'])