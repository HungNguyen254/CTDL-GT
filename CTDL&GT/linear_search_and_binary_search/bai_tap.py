a = [1,5,2,3,4,3,5,3,6,5,7,8,5,5,9,10]
a.sort()
print(a)
def binary_search(a, value, low, high):
    result = []
    if low <= high:
        mid = (low + high) // 2
        if a[mid] == value:
            result.append(mid)
            result += binary_search(a, value, low, mid - 1)
            result += binary_search(a, value, mid + 1, high)
        elif a[mid] > value:
            result += binary_search(a, value, low, mid - 1)
        else:
            result += binary_search(a, value, mid + 1, high)
    return result
value = 3
result = binary_search(a,value,0,len(a)-1)
if len(result) != 0:
    print(f'Gia tri{value} xuat hien o cac vi tri:{result}')
else:
    print(f'Khong tim thay gia tri {value}')