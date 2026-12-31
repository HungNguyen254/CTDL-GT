"""
Bài 2.
Tạo 1 danh sách lưu thông tin các sinh viên. Mỗi sinh viên gồm: Mã sinh viên, họ tên, quê quán (quê quán lưu theo dạng: xã – tỉnh. Ví dụ: xã Thanh Oai - tỉnh Hà Nội; xã Nho Quan - tỉnh Ninh Bình).
Cài đặt chắc năng tìm kiếm theo tìm kiếm nhị phân để tìm thông tin các sinh viên theo xã hoặc theo tỉnh.
Hiển thị tất cả thông tin các sinh viên được tìm thấy.
"""
students = [
    {'id':'S01','name':'Nguyen Viet Hung','hometown':'xa hihihaha - Thanh Pho Hai Duong'},
    {'id':'S02','name':'Nguyen Van Hung','hometown':'xa bo con - Tinh Ben Tre'},
    {'id':'S03','name':'Nguyen Viet Bao','hometown':'tinh lam dong - Thanh Pho Da Lat'},
    {'id':'S04','name':'Thien Ly Oi','hometown':'xa j97 - Tinh Ben Tre'}
]
list1 = list2 = students[:]
list1.sort(key=lambda st: st['hometown'].split('-')[0].strip().split()[1:])
list2.sort(key=lambda st: st['hometown'].split('-')[1].strip().split()[1:])
# print(list1)
def binary_search_by_village(a,value,low,hight):
    if low <= hight:
        mid = (low+hight)//2
        value = value.strip().lower()
        compare_hometown = ' '.join(a[mid]['hometown'].split('-')[0].strip().split()[1:])
        if value in compare_hometown:
            left=right=mid
            while left >= 0 and value in ' '.join(a[left]['hometown'].split('-')[0].strip().split()[1:]):
                left -= 1
            while right < len(a) and value in ' '.join(a[right+1]['hometown'].split('-')[0].strip().split()[1:]):
                right += 1
            return a[left:right+1]
        elif compare_hometown < value:
            return binary_search_by_village(a,value,mid+1,hight)
        else:
            return binary_search_by_village(a,value,low,mid-1)
    return []
# list1.sort(key=lambda p: p['hometown'].lower())
value = ' bo con'
result = binary_search_by_village(list1,value,0,len(list1) -1)
if result:
    print(f'Tim thay{value} trong danh sach,danh sach tim thay:')
    for id,name,hometown in result:
        id,name,hometown = students.value()
        print(f'Ma sinh vien:{id} - Ho ten:{name} - que quan:{hometown}')
else:
    print('Khong tim thay sinh vien')