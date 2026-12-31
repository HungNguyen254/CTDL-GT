def find_pair_sum_brute(a,x): #quay lui vét cạn tuyến tính
    for i in range(len(a)):
        for j in range(i+1,len(a)):
            if a[i] + a[j] == x:
                return i,j
    return None,None
def find_pair_sum_sorted(a,x): #quay lui vét cạn sắp xếp
    low,hight = 0,len(a) -1
    while low < hight:
        total = a[low] + a[hight]
        if total == x:
            return low,hight
        elif total < x:
            low += 1
        else:
            hight -= 1
    return None,None
def find_pair_sum_hash(a,x): #quay lui vét cạn sử dụng dict
    seen = {}
    for j in range(len(a)):
        need = x - a[j]
        if need in seen:
            return seen[need],j
        seen[a[j]] = j
    return None
#tìm tổng theo khoảng
def build_prefix(a):
    prefix = [0]
    for i in a:
        prefix.append(prefix[-1] + i)
    return prefix

def range_sum(prefix,low,hight):
    return prefix[hight] - prefix[low]
#
a = [320,150,300,200,250,450,330,750]
# a.sort()
# print(a)
# sum = 476
# i,j = find_pair_sum_hash(a,sum)
# if i is not None:
#     print(f'Tim thay cap o vi tri:({i},{j})')
# else:
#     print(f'Khong tim thay cap nao co tong:{sum}')
prefix = build_prefix(a)
low,hight = 0,3
print(f'Tổng từ vị trí 2 đến vị trí 4 là: {range_sum(prefix,low,hight)}')
print(f'tổng các phần tử từ vị trí 3 đến 5 là bao nhiêu:{range_sum(prefix,2,5)}')
print(prefix)