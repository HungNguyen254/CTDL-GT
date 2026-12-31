staff = [
    {'staff_code':'S01','staff_name':'Nguyen Hung','department':'IT'},
    {'staff_code':'S02','staff_name':'Nguyen Thu Thuy','department':'Ke toan'},
    {'staff_code':'S03','staff_name':'Nguyen Van A','department':'Marketing'}
]
# def binary_search(a,value,low,hight):
#     if low <= hight:
#         mid = (low + hight) //2
#         name = value.strip().lower()
#         compare_name = a[mid]['staff_name'].strip().lower()
#         if value.strip().lower() in a[mid]['staff_name']:
#             left,right = mid,mid
#             while left >= 0 and value.strip().lower() in a[left]['staff_name'].strip().lower():
#                 left -= 1
#             while right < len(a) and value.strip().lower() in a[right]['staff_name'].strip().lower():
#                 right += 1
#             return left + 1,right - 1
#         elif value > compare_name.split()[-1]:
#             return binary_search(a,value,mid+1,hight)
#         else:
#             return binary_search(a,value,low,mid-1)
#     return None,None
def binary_search(a, name, low, hight):
    if low <= hight:
        mid = (low + hight) // 2

        name = name.strip().lower()
        compare_name = a[mid]["staff_name"].strip().lower()


        if name in compare_name:
            left, right = mid, mid
            while left >= 0 and name in a[left]["staff_name"].strip().lower():
                left -= 1
            while right<len(a) and name in a[right]["staff_name"].strip().lower():
                right += 1
            return left+1, right-1
        elif name > compare_name.split()[-1]:
            return binary_search(a,name,mid+1, hight)
        else:
            return binary_search(a,name,low,mid-1)
    return None,None
value = 'Hung'
left,right = binary_search(staff,value,0,len(staff) -1)
if left is not None:
    print(f'Tim thay{value} trong danh sach,danh sach tim thay:')
    for i in range(left,right+1):
        print(f'Ma nhan vien:{staff[i]['staff_code']} - Ho ten:{staff[i]['staff_name']} - Phong ban:{staff[i]['department']}')
else:
    print('Khong tim thay nhan vien')