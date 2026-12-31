"""
Tạo 1 danh sách lưu thông tin các bộ phim. Mỗi bộ phim gồm: Mã bộ phim, tên bộ phim, phòng chiếu, giờ chiếu.
Yêu cầu thực hiện:
Hiển thị danh sách các bộ phim tăng dần theo tên bộ phim.
Khi tên bộ phim trùng nhau thì sắp xếp tăng dần theo giờ chiếu.

Chạy thử với dữ liệu mẫu.
Yêu cầu phụ: Sắp xếp theo phương pháp trộn (merge sort)
DL mẫu:
samples = [
    {"id":"phim1","name":"Mai","room":"C01","time":"11:00"},
    {"id":"phim2","name":"Doremon","room":"C02","time":"10:00"},
    {"id":"phim3","name":"Mai","room":"C01","time":"09:00"},
    {"id":"phim4","name":"Pokemon","room":"C03","time":"13:00"},
    {"id":"phim5","name":"Mai","room":"C02","time":"08:00"}
]
bài toán 2: ghế trống giảm,cùng ghế giờ tăng rồi phòng tăng => bổ sung thêm thông số ghế,trạng thái
"""
samples = [
    {"id":"phim1","name":"Mai","room":"C01","time":"11:00","empty_seats":30,"status":"True"},
    {"id":"phim2","name":"Doremon","room":"C02","time":"10:00","empty_seats":50,"status":"True"},
    {"id":"phim3","name":"Mai","room":"C01","time":"09:00","empty_seats":30,"status":"True"},
    {"id":"phim4","name":"Pokemon","room":"C03","time":"13:00","empty_seats":0, "status":"False"},
    {"id":"phim5","name":"Mai","room":"C02","time":"08:00","empty_seats":30,"status":"True"},
]
def compare_product(p1, p2):
    if p1['empty_seats'] != p2['empty_seats']:
        return p1['empty_seats'] > p2['empty_seats']
    if p1['time'] != p2['time']:
        return p1['time'] < p2['time']          
    return p1['room'] < p2['room']  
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
result = merger_sort(samples)
print('danh sach sap xep giam dan theo ten(neu ten trung thi xep theo gia)')
for i in result:
    print(i['id'],i['name'],i['time'],i['empty_seats'],i['status'])