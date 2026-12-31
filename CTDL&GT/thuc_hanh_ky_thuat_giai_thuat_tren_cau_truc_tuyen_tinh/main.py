""" 
Bài 1. Tìm hai ngày có lượng khách đạt chỉ tiêu
Một quán cà phê thống kê số lượng khách trong 7 ngày:
so_khach = [35, 42, 28, 50, 30, 45, 25]
Chủ quán muốn tìm hai ngày có tổng số khách bằng 70 người để phục vụ việc phân tích doanh thu.
Yêu cầu:
Viết hàm tìm tất cả các cặp ngày có tổng số khách bằng 70.
Sử dụng hai vòng lặp lồng nhau.
Không được ghép một ngày với chính nó.
Không in trùng một cặp ngày.
Hiển thị số thứ tự của hai ngày và lượng khách tương ứng.
Bài 2. Tìm hai sản phẩm có tổng giá bằng ngân sách
Một khách hàng có ngân sách 500 nghìn đồng để mua hai sản phẩm.
Danh sách giá sản phẩm đã được sắp xếp tăng dần:
gia_san_pham = [50, 100, 150, 200, 250, 300, 350, 400]
Yêu cầu:
1.     Viết hàm tim_san_pham(gia_san_pham, ngan_sach).
2.     Sử dụng hai biến low và high.
3.     Nếu tổng hai giá nhỏ hơn ngân sách, tăng low.
4.     Nếu tổng hai giá lớn hơn ngân sách, giảm high.
5.     Tìm và in tất cả các cặp sản phẩm có tổng giá bằng ngân sách.
6.     Không sử dụng hai vòng lặp lồng nhau.
Bài 3. Ghép hai ca làm việc đạt tổng thời gian quy định
Một công ty có danh sách thời lượng các ca làm việc (đơn vị: giờ), đã được sắp xếp tăng dần:
thoi_gian = [1, 2, 3, 4, 5, 6, 7, 8, 9]
Người quản lý muốn tìm hai ca làm việc có tổng thời lượng đúng bằng 10 giờ.
Yêu cầu:
1.     Sử dụng thuật toán hai con trỏ low và high.
2.     Tìm các cặp thời lượng có tổng bằng 10.
3.     Không sử dụng hai vòng lặp lồng nhau.
4.     In ra tất cả các cặp tìm được.
5.     Giải thích vì sao thuật toán hai con trỏ phù hợp khi danh sách đã được sắp xếp.
Bài 4. Tìm hai sản phẩm có tổng giá bằng số tiền khách hàng có
Một khách hàng muốn mua hai sản phẩm với tổng giá đúng bằng 350 nghìn đồng.
Danh sách giá sản phẩm:
gia = [120, 80, 150, 200, 100, 250, 50]
Yêu cầu:
1.     Viết hàm tim_cap_san_pham(gia, x).
2.     Sử dụng kiểu dữ liệu dict để lưu các giá trị đã duyệt.
3.     Với mỗi phần tử, xác định giá trị còn thiếu:
can_tim = x - gia[i]
4.     Kiểm tra giá trị cần tìm có tồn tại trong dict hay không.
5.     Nếu tìm thấy, in ra hai giá sản phẩm và vị trí tương ứng.
6.     Không sử dụng hai vòng lặp lồng nhau.
Bài 5. Tìm hai khoản thu đạt chỉ tiêu doanh thu
Một cửa hàng ghi nhận các khoản thu trong ngày:
khoan_thu = [150, 250, 100, 300, 200, 350, 50]
Người quản lý muốn tìm hai khoản thu có tổng bằng 500 nghìn đồng.
Yêu cầu:
1.     Sử dụng dict để lưu giá trị và vị trí các khoản thu đã duyệt.
2.     Tìm tất cả các cặp khoản thu có tổng bằng 500.
3.     Mỗi khoản thu chỉ được sử dụng một lần trong một cặp.
4.     Không in trùng các cặp.
5.     So sánh cách giải bằng dict với cách giải sử dụng hai vòng lặp ở Bài 1.
Bài 6. Kiểm tra hai mặt hàng có đáp ứng mức chi tiêu dự kiến
Một nhân viên mua hàng cần lựa chọn hai mặt hàng có tổng giá bằng 600 nghìn đồng.
Danh sách giá:
gia_hang = [180, 220, 150, 350, 250, 400, 200, 300]
Yêu cầu:
1.     Viết hàm tìm hai mặt hàng có tổng giá bằng 600.
2.     Sử dụng dict để lưu các phần tử đã duyệt.
3.     Trả về danh sách các cặp vị trí tìm được.
4.     Đảm bảo mỗi cặp chỉ xuất hiện một lần.
5.     Nếu không có cặp phù hợp, trả về danh sách rỗng.
6.     Phân tích độ phức tạp thời gian của thuật toán.
Bài 7. Tính tổng doanh thu trong một khoảng ngày
Một cửa hàng ghi nhận doanh thu trong 7 ngày liên tiếp (đơn vị: triệu đồng):
doanh_thu = [10, 15, 12, 20, 18, 25, 30]
Người quản lý muốn biết tổng doanh thu từ ngày thứ 3 đến ngày thứ 6.
Yêu cầu:
1.     Xây dựng danh sách prefix_sum lưu tổng tiền tố.
2.     Sử dụng danh sách tổng tiền tố để tính tổng doanh thu trong khoảng ngày được yêu cầu.
3.     Viết hàm:
def tinh_doanh_thu(doanh_thu, left, right):
    pass
4.     Cho phép người dùng nhập nhiều khoảng ngày khác nhau.
5.     Mỗi truy vấn phải được tính bằng cách sử dụng mảng tổng tiền tố.
Bài 8. Thống kê số lượng sản phẩm bán ra trong một khoảng thời gian
Một cửa hàng ghi nhận số lượng sản phẩm bán được trong 10 ngày:
so_luong = [12, 15, 10, 18, 20, 14, 16, 25, 22, 18]
Người quản lý muốn thực hiện nhiều truy vấn:
·       Tính tổng số sản phẩm bán từ ngày 1 đến ngày 5.
·       Tính tổng số sản phẩm bán từ ngày 3 đến ngày 8.
·       Tính tổng số sản phẩm bán từ ngày 6 đến ngày 10.
·       Tính tổng số sản phẩm bán từ ngày 2 đến ngày 9.
Yêu cầu:
1.     Tạo mảng tổng tiền tố.
2.     Viết hàm tính tổng đoạn con.
3.     Xử lý nhiều truy vấn liên tiếp.
4.     Không tính lại tổng từ đầu cho mỗi truy vấn.
5.     So sánh số phép tính khi sử dụng cách cộng thông thường và cách sử dụng tổng tiền tố.
Bài 9. Xây dựng chương trình phân tích dữ liệu bán hàng
Một cửa hàng có dữ liệu doanh thu trong tháng như sau:
doanh_thu = [
    120, 150, 100, 200, 180,
    250, 130, 170, 220, 160,
    140, 190, 210, 110, 230
]
Người quản lý muốn xây dựng chương trình hỗ trợ phân tích doanh thu.
Yêu cầu thực hiện:
Chức năng 1: Tìm hai ngày có tổng doanh thu bằng 400 triệu đồng.
·       Sử dụng hai vòng lặp lồng nhau.
·       In ra ngày và doanh thu tương ứng.
Chức năng 2: Tìm hai ngày có tổng doanh thu bằng 400 triệu đồng.
·       Sử dụng dict.
·       So sánh với kết quả của chức năng 1.
Chức năng 3: Tính tổng doanh thu trong một khoảng ngày bất kỳ.
·       Sử dụng mảng tổng tiền tố.
·       Cho phép người dùng nhập ngày bắt đầu và ngày kết thúc.
Chức năng 4: Đánh giá thuật toán.
·       So sánh hai cách tìm kiếm ở chức năng 1 và 2.
·       Phân tích độ phức tạp thời gian.
·       Giải thích tại sao mảng tổng tiền tố phù hợp khi phải thực hiện nhiều truy vấn tính tổng.
"""
guests =[35,42,28,50,30,45,25]
def find_pair_sum_brute(a,value):
    result = []
    for i in range(len(a)):
        for j in range(i+1,len(a)):
            if a[i] + a[j] == value:
                result.append((i,j))
    if len(result) > 0:
        return result
    return None
value = 70
result = find_pair_sum_brute(guests,value)
if result is not None:
    print(f'Tim thay cac cap ngay co gia tri la 70:\n{result}')
else:
    print('khong co cap ngay nao co gia tri la 70')
#Bai 2
product_price = [50, 100, 150, 200, 250, 300, 350, 400]
def find_pair_sum_sorted(a,value):
    result = []
    low,hight = 0,len(a) -1
    while low < hight:
        total = a[low] + a[hight]
        if total == value:
            result.append((low,hight))
            low += 1
            hight -= 1
        elif total < value:
            low += 1
        else:
            hight -= 1
    if len(result) > 0:
        return result
    return None
budget = 500
result2 = find_pair_sum_sorted(product_price,budget)
print(result2)
if result2 is not None:
    print(f'===============================================')
    for i, j in result2:
        print(f'san pham co tong gia bang ngan sach: ({i}, {j})-gia:{product_price[i]}+{product_price[j]}={budget}')
    print(f'===============================================')
else:
    print(f'Khong co san pham nao co tong gia bang ngan sach')
#Bai 3
""" 
Bài 3. Ghép hai ca làm việc đạt tổng thời gian quy định
Một công ty có danh sách thời lượng các ca làm việc (đơn vị: giờ), đã được sắp xếp tăng dần:
thoi_gian = [1, 2, 3, 4, 5, 6, 7, 8, 9]
Người quản lý muốn tìm hai ca làm việc có tổng thời lượng đúng bằng 10 giờ.
Yêu cầu:
1.     Sử dụng thuật toán hai con trỏ low và high.
2.     Tìm các cặp thời lượng có tổng bằng 10.
3.     Không sử dụng hai vòng lặp lồng nhau.
4.     In ra tất cả các cặp tìm được.
5.     Giải thích vì sao thuật toán hai con trỏ phù hợp khi danh sách đã được sắp xếp.
"""
time = [1, 2, 3, 4, 5, 6, 7, 8, 9]
def find_pair_sum_sortedv2(a,value):
    result = []
    low,hight = 0,len(a)-1
    while low< hight:
        total = a[low] + a[hight]
        if total == value:
            result.append((low,hight))
            low += 1
            hight -= 1
        elif total < value:
            low += 1
        else:
            hight -= 1
    if len(result) > 0:
        return result
    return None
duration = 10
result3 = find_pair_sum_sortedv2(time,duration)
if result3 is not None:
    print(f'===============================================')
    for i,j in result3:
        print(f'ca lam viec co tong thoi gian = 10:({i},{j})||tong thoi gian:{time[i]} + {time[j]} = {duration}')
    print(f'===============================================')
else:
    print(f'Khong tim thay ca lam viec nao co tong thoi gian bang 10')
#Bai 4
""" 
Bài 4. Tìm hai sản phẩm có tổng giá bằng số tiền khách hàng có
Một khách hàng muốn mua hai sản phẩm với tổng giá đúng bằng 350 nghìn đồng.
Danh sách giá sản phẩm:
gia = [120, 80, 150, 200, 100, 250, 50]
Yêu cầu:
1.     Viết hàm tim_cap_san_pham(gia, x).
2.     Sử dụng kiểu dữ liệu dict để lưu các giá trị đã duyệt.
3.     Với mỗi phần tử, xác định giá trị còn thiếu:
can_tim = x - gia[i]
4.     Kiểm tra giá trị cần tìm có tồn tại trong dict hay không.
5.     Nếu tìm thấy, in ra hai giá sản phẩm và vị trí tương ứng.
6.     Không sử dụng hai vòng lặp lồng nhau.
"""
price = [120, 80, 150, 200, 100, 250, 50]
def find_pair_sum_hash(a,value):
    seen = {}
    for j in range(len(a)):
        need = value - a[j]
        if need in seen:
            return seen[need],j
        seen[a[j]] =j
    return None
total_price = 350
print(price)
i4,j4 = find_pair_sum_hash(price,total_price)
if i4 is not None:
    print(f'===============================================')
    print(f'Tim thay 2 san pham co tong gia tri bang {total_price} o vi tri:({i4},{j4})||gia:{price[i4]} + {price[j4]} = {total_price}')
    print(f'===============================================')
else:
    print(f'khong tim thya cap san pham nao')

#Bai 5
""" 
Bài 5. Tìm hai khoản thu đạt chỉ tiêu doanh thu
Một cửa hàng ghi nhận các khoản thu trong ngày:
khoan_thu = [150, 250, 100, 300, 200, 350, 50]
Người quản lý muốn tìm hai khoản thu có tổng bằng 500 nghìn đồng.
Yêu cầu:
1.     Sử dụng dict để lưu giá trị và vị trí các khoản thu đã duyệt.
2.     Tìm tất cả các cặp khoản thu có tổng bằng 500.
3.     Mỗi khoản thu chỉ được sử dụng một lần trong một cặp.
4.     Không in trùng các cặp.
5.     So sánh cách giải bằng dict với cách giải sử dụng hai vòng lặp ở Bài 1.
"""
Revenue = [150, 250, 100, 300, 200, 350, 50]
def find_pair_sum_hash2(a,value):
    seen = {}
    result = []
    for i in range(len(a)):
        need = value - a[i]
        if need in seen:
            for j in seen[need]:
                result.append((i,j))
        if a[i] not in seen:
            seen[a[i]] = []
        seen[a[i]].append(i)
    if len(result) > 0:
        return result
    return None
total_revenue = 500
result5 = find_pair_sum_hash2(Revenue,total_revenue)
if result5 is not None:
    print(f'===============================================')
    for i,j in result5:
        print(f'tim thay cap co ban ghi o vi tri:({i},{j})|| Khoan thu:{Revenue[i]} + {Revenue[j]} = {total_revenue}')
    print(f'===============================================')
else:
    print(f'Khong tim thay cap nao')
#bai 6
""" 
Bài 6. Kiểm tra hai mặt hàng có đáp ứng mức chi tiêu dự kiến
Một nhân viên mua hàng cần lựa chọn hai mặt hàng có tổng giá bằng 600 nghìn đồng.
Danh sách giá:
gia_hang = [180, 220, 150, 350, 250, 400, 200, 300]
Yêu cầu:
1.     Viết hàm tìm hai mặt hàng có tổng giá bằng 600.
2.     Sử dụng dict để lưu các phần tử đã duyệt.
3.     Trả về danh sách các cặp vị trí tìm được.
4.     Đảm bảo mỗi cặp chỉ xuất hiện một lần.
5.     Nếu không có cặp phù hợp, trả về danh sách rỗng.
6.     Phân tích độ phức tạp thời gian của thuật toán.
"""
product_price2= [180, 220, 150, 350, 250, 400, 200, 300]
def find_pair_sum_hash3(a,value):
    seen = {}
    result = []
    for i in range(len(a)):
        need = value - a[i]
        if need in seen:
            for j in seen[need]:
                result.append((i,j))
        if a[i] not in seen:
            seen[a[i]] = []
        seen[a[i]].append(i)
    if len(result) > 0:
        return result
    return []
total_price2 = 600
result6 = find_pair_sum_hash3(product_price2,total_price2)
if result6 != []:
    print(f'===============================================')
    for i,j in result6:
        print(f'Tim thay cap co ban ghi co tong {total_price2} o vi tri:({i},{j}) || gia: {product_price2[i]} + {product_price2[j]} = {total_price2}')
    print(f'===============================================')
else:
    print('Khong tim thay cap nao')
#bai 7
""" 
Bài 7. Tính tổng doanh thu trong một khoảng ngày
Một cửa hàng ghi nhận doanh thu trong 7 ngày liên tiếp (đơn vị: triệu đồng):
doanh_thu = [10, 15, 12, 20, 18, 25, 30]
Người quản lý muốn biết tổng doanh thu từ ngày thứ 3 đến ngày thứ 6.
Yêu cầu:
1.     Xây dựng danh sách prefix_sum lưu tổng tiền tố.
2.     Sử dụng danh sách tổng tiền tố để tính tổng doanh thu trong khoảng ngày được yêu cầu.
3.     Viết hàm:
def tinh_doanh_thu(doanh_thu, left, right):
    pass
4.     Cho phép người dùng nhập nhiều khoảng ngày khác nhau.
5.     Mỗi truy vấn phải được tính bằng cách sử dụng mảng tổng tiền tố.
"""
Revenue2 =  [10, 15, 12, 20, 18, 25, 30]
def build_prefix(a):
    prefix = [0]
    for i in a:
        prefix.append(prefix[-1]+i)
    return prefix
def range_sum(prefix,low,hight):
    return prefix[hight] - prefix[low]
prefix = build_prefix(Revenue2)
low,hight = 3,7
print(f'===============================================')
print(f'Tong doanh thu tu ngay 3 den ngay 6: {range_sum(prefix,low,hight)}')
print(f'===============================================')

#bai 8 :
""" 
Bài 8. Thống kê số lượng sản phẩm bán ra trong một khoảng thời gian
Một cửa hàng ghi nhận số lượng sản phẩm bán được trong 10 ngày:
so_luong = [12, 15, 10, 18, 20, 14, 16, 25, 22, 18]
Người quản lý muốn thực hiện nhiều truy vấn:
·       Tính tổng số sản phẩm bán từ ngày 1 đến ngày 5.
·       Tính tổng số sản phẩm bán từ ngày 3 đến ngày 8.
·       Tính tổng số sản phẩm bán từ ngày 6 đến ngày 10.
·       Tính tổng số sản phẩm bán từ ngày 2 đến ngày 9.
Yêu cầu:
1.     Tạo mảng tổng tiền tố.
2.     Viết hàm tính tổng đoạn con.
3.     Xử lý nhiều truy vấn liên tiếp.
4.     Không tính lại tổng từ đầu cho mỗi truy vấn.
5.     So sánh số phép tính khi sử dụng cách cộng thông thường và cách sử dụng tổng tiền tố.
"""
quantity = [12, 15, 10, 18, 20, 14, 16, 25, 22, 18]
def build_prefix2(a):
    prefix = [0]
    for i in a:
        prefix.append(prefix[-1]+i)
    return prefix
def range_sum2(prefix,low,hight):
    return prefix[hight] - prefix[low]
prefix = build_prefix(quantity)
print(f'tổng số sản phẩm bán từ ngày 1 đến ngày 5: {range_sum2(prefix,1,6)}')
print(f'tổng số sản phẩm bán từ ngày 3 đến ngày 8: {range_sum2(prefix,3,8)}')
print(f'tổng số sản phẩm bán từ ngày 6 đến ngày 10: {range_sum2(prefix,6,10)}')
print(f'tổng số sản phẩm bán từ ngày 2 đến ngày 9: {range_sum2(prefix,2,9)}')
""" 
Bài 9. Xây dựng chương trình phân tích dữ liệu bán hàng
Một cửa hàng có dữ liệu doanh thu trong tháng như sau:
doanh_thu = [
    120, 150, 100, 200, 180,
    250, 130, 170, 220, 160,
    140, 190, 210, 110, 230
]
Người quản lý muốn xây dựng chương trình hỗ trợ phân tích doanh thu.
Yêu cầu thực hiện:
Chức năng 1: Tìm hai ngày có tổng doanh thu bằng 400 triệu đồng.
·       Sử dụng hai vòng lặp lồng nhau.
·       In ra ngày và doanh thu tương ứng.
Chức năng 2: Tìm hai ngày có tổng doanh thu bằng 400 triệu đồng.
·       Sử dụng dict.
·       So sánh với kết quả của chức năng 1.
Chức năng 3: Tính tổng doanh thu trong một khoảng ngày bất kỳ.
·       Sử dụng mảng tổng tiền tố.
·       Cho phép người dùng nhập ngày bắt đầu và ngày kết thúc.
Chức năng 4: Đánh giá thuật toán.
·       So sánh hai cách tìm kiếm ở chức năng 1 và 2.
·       Phân tích độ phức tạp thời gian.
·       Giải thích tại sao mảng tổng tiền tố phù hợp khi phải thực hiện nhiều truy vấn tính tổng.
"""
def hihiaha(a,value):
    prefix =[0]
    for i in a:
        prefix.append(prefix[-1]+i)
    return prefix
def sum_range(prefix,low,hight):
    return prefix[hight] - prefix[low] 