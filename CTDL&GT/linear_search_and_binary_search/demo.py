def binary_search(a,target):
    low,hight,step = 0,len(a) -1,0
    while low <= hight:
        mid = (low + hight) // 2
        step += 1
        if a[mid] == target:
            return mid,step
        elif a[mid] < target:
            low = mid + 1
        else:
            hight = mid - 1
    return None,step
def binary_search_de_quy(a,value,low,hight):
    if low <= hight:
        mid = (low + hight) //2
        if a[mid] == value:
            return mid
        elif a[mid] > value:
            return binary_search_de_quy(a,value,low,mid-1)
        else:
            return binary_search_de_quy(a,value,mid + 1,hight)
    return None
# a = ["cuong",'nam','hung','thao','bao']
# a.sort()
# print(a)
# name = input('\nNhap ten can xem:')
# index,step = binary_search(a,name)
# if index is not None:
#     print(f'tim thay o vi tri :{index}')
#     print(f'so lan tim kiem:{step}')
# else:
#     print('khong tim thay index')
a = [1,2,3,4,5,6,7]
a.sort()
value = 3
if binary_search_de_quy(a,value,0,len(a)-1) is not None:
    print(f'Tim thay phan tu {value} trong mang')
else:
    print(f'Khong tim thay phan tu {value} trong mang')