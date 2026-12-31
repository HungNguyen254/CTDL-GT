"""
Bài 2.
Tạo 1 danh sách lưu thông tin các sinh viên. Mỗi sinh viên gồm: Mã sinh viên, họ tên, quê quán (quê quán lưu theo dạng: xã – tỉnh. Ví dụ: xã Thanh Oai - tỉnh Hà Nội; xã Nho Quan - tỉnh Ninh Bình).
Cài đặt chắc năng tìm kiếm theo tìm kiếm nhị phân để tìm thông tin các sinh viên theo xã hoặc theo tỉnh.
Hiển thị tất cả thông tin các sinh viên được tìm thấy.

Bài 3.
Tạo 1 danh sách lưu thông tin các cầu thủ. Mỗi cầu thủ gồm: Mã cầu thủ, họ tên, vị trí thi đấu.
Cài đặt chắc năng tìm kiếm nhị phân để tìm các cầu thủ theo vị trí thi đấu.
Hiển thị thông tin tất cả các cầu thủ được tìm thấy.
"""

player = [
    {'id':'P01','name':'Ronaldo','position':'Striker'},
    {'id':'P02','name':'Messi','position':'CM'},
    {'id':'P03','name':'Orchoar','position':'GoalKeeper'},
    {'id':'P04','name':'DrinkWater','position':'CM'},
    {'id':'P05','name':'lamine yamal','position':'LW'}
]
def binary_search(a,value,low,hight):
    if low <= hight:
        mid = (low + hight) //2 
        value = value.strip().lower()
        compare_pos = a[mid]['position'].strip().lower()
        if value in compare_pos:
            left,right = mid,mid
            while left >= 0 and value in a[left]['position'].strip().lower():
                left -= 1
            while right < len(a) and value in a[right]['position'].strip().lower():
                right += 1
            return left+1,right-1
        elif value > compare_pos:
            return binary_search(a,value,mid+1,hight)
        else:
            return binary_search(a,value,low,mid-1)
    return None,None
player.sort(key=lambda p: p['position'].lower())
value = 'CM'
left,right = binary_search(player,value,0,len(player)-1)
if left is not None:
    print(f'Tim thay cau thu o vi tri {value} trong danh sach')
    for i in range(left,right+1):
        print(f'Id cau thu:{player[i]['id']} - ten cau thu:{player[i]['name']} - vi tri:{player[i]['position']}')
else:
    print('Khong tim thay cau thu')