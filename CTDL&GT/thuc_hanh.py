"""
Bài 1.
Sử dụng danh sách kiểu stack để lưu thông tin về các công việc phải làm.
Thông tin mỗi công việc bao gồm: Mã công việc, tên công việc, ngày thực hiện, trạng thái
Xây dựng các phương thức và cài đặt 1 menu sau:
--------------- QUẢN LÝ CÔNG VIỆC -----------------
1.	Thêm mới 1 công việc
2.	Hiển thị tất cả công việc
3.	Tìm kiếm công việc theo mã công việc
4.	Tìm kiếm công việc theo tên công việc
5.	Cập nhật thông tin công việc
6.	Thoát.
"""
class Job:
    def __init__(self,job_code,job_name,job_date,job_status):
        self.job_code = job_code
        self.job_name = job_name
        self.job_date = job_date
        self.job_status = job_status
class Stack_job:
    def __init__(self):
        self.items = []
    def is_empty(self):
        return len(self.items) == 0
    def pop(self):
        return None if self.is_empty() else self.items.pop()
    def peek(self):
        return None if self.is_empty() else self.items[-1]
    def add_job(self,new_job):
        self.items.append(new_job)
    def show_list_job(self):
        if len(self.items) == 0:
            print('Danh sach cong viec dang rong')
        else:
            for job in self.items:
                    print('-----------------------------')
                    print('Ma cong viec:',job.job_code) 
                    print('Ten cong viec:',job.job_name) 
                    print('Ngay lam:',job.job_date) 
                    print('Trang thai:',job.job_status) 
                    print('-----------------------------')
    def find_job_with_code(self,code):
        for job in self.items:
            if job.job_code == code:
                return job
        return None
    def find_job_with_name(self,name):
        for job in self.items:
            if job.job_name == name:
                return job
        return None
    def update_job(self,code):
        job = self.find_job_with_code(code)
        if job != None:
            print('Nhap thong tin moi cua cong viec')
            job.job_code = input('Nhap ma moi cua cong viec').strip().upper()
            job.job_name = input('Nhap ten moi cua cong viec').strip().upper()
            job.job_date = input('Nhap ngay moi cua cong viec').strip()
            job.job_status = input('Nhap trang thai moi cua cong viec').strip()
        else:
            print('Khong tim thay cong viec')
def main():
    choice = '' 
    ds = Stack_job()
    while choice != '6':
        print("""
1.	Thêm mới 1 công việc
2.	Hiển thị tất cả công việc
3.	Tìm kiếm công việc theo mã công việc
4.	Tìm kiếm công việc theo tên công việc
5.	Cập nhật thông tin công việc
6.	Thoát
""")
        choice = input('Nhap lua chon cua ban:')
        if choice == '1':
            code = input('Ma cong viec:').strip().upper()
            name = input('Ten cong viec:').strip().upper()
            date = input('Ngay lam cong viec:').strip()
            status = input('trang thai cong viec:').strip()
            new_job = Job(code,name,date,status)
            ds.add_job(new_job)
            print('Da them cong viec moi thanh cong')
        elif choice == '2':
            ds.show_list_job()
        elif choice == '3':
            code_find = input('Nhap ma cong viec can tim:').strip().upper()
            job = ds.find_job_with_code(code_find)
            if job == None:
                print('Khong tim thay ma cong viec')
            elif job != None:
                print('-----------------------------')
                print('Ma cong viec:',job.job_code) 
                print('Ten cong viec:',job.job_name) 
                print('Ngay lam:',job.job_date) 
                print('Trang thai:',job.job_status)
                print('-----------------------------')
        elif choice =='4':
            name_find = input('Nhap ten cong viec can tim:').strip().upper()
            job = ds.find_job_with_name(name_find)
            if job == None:
                print('Khong tim thay ten cong viec')
            elif job != None:
                 print('-----------------------------')
                 print('Ma cong viec:',job.job_code) 
                 print('Ten cong viec:',job.job_name) 
                 print('Ngay lam:',job.job_date) 
                 print('Trang thai:',job.job_status) 
                 print('-----------------------------')
        elif choice == '5':
            code_find = input('Nhap ma cong viec can tim:').strip().upper()
            ds.update_job(code_find)
        elif choice == '6':
            break
        else:
            print('Lua chon ko hop le')
main()
        