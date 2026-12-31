"""
Sắp xếp danh sách sản phẩm tăng dần theo tên sản phẩm
nếu tên trùng nhau thì sắp xếp giảm dần theo giá
nếu giá trùng nhau thì tăng dần theo năm sản xuất
sắp xếp theo thuật toán merge sort
"""
sample =[
    {'id':'p01','name':'May tinh','price':150000,'year':2024},
    {'id':'p02','name':'tu lanh','price':80000,'year':2025},
    {'id':'p03','name':'quat','price':30000,'year':2026},
    {'id':'p04','name':'dien thoai','price':100000,'year':2022},
    {'id':'p05','name':'dien thoai','price':100000,'year':2023}
]
def compare_product(p1,p2):
    if p1['name'] != p2['name']:
        return p1['name'] < p2['name']
    elif p1['price'] != p2['price']:
        return p1['price'] > p2['price']
    else:
        return p1['year'] < p2['year']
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
print('danh sach sap xep giam dan theo ten(neu ten trung thi xep theo gia,neu gia trung thi sap xep theo nam)')
for i in result:
    print(i['id'],i['name'],i['price'],i['year'])