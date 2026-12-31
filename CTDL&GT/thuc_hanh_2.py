"""
Bài 2.
Sử dụng danh sách kiểu queue để lưu thông tin về các tiến trình công việc.
Thông tin mỗi tiến trình công việc bao gồm: Mã tiến trình công việc, tên tiến trình công việc, người thực hiện
Xây dựng các phương thức và cài đặt 1 menu sau:
--------------- QUẢN LÝ CÔNG VIỆC -----------------
1.	Thêm mới 1 tiến trình công việc (enqueu)
2.	Hiển thị tất cả tiến trình công việc 
3.	Hiển thị tiến trình công việc đầu tiên (dequeue)
4.	Cập nhật thông tin tiến trình công việc
5.	Thoát.
"""
class Job:
    def __init__(self,job_code,job_name,job_date,job_status):
        self.job_code = job_code
        self.job_name = job_name
        self.job_date = job_date
        self.job_status = job_status
class Job_Queue:
    def __init__(self):
        self.items = []
    def is_empty(self):
        return len(self.items) == 0
    def enqueue(self,new_process):
        self.items.append(new_process)
    def show_processs(self):
        if len(self.items) == 0:
            return None
        else:
             for job in self.items:
                                print('-----------------------------')
                                print('Ma cong viec:',job.job_code) 
                                print('Ten cong viec:',job.job_name) 
                                print('Ngay lam:',job.job_date) 
                                print('Trang thai:',job.job_status) 
                                print('-----------------------------')
    def take_first_process(self):
        if self.is_empty():
            return None
        return self.items.pop(0)
    def update_process(self,code):
        for i in self.items:
            if i.job_code == code:
                print('Nhap thong tin moi cua cong viec')
                i.job_code = input('Nhap ma moi cua cong viec').strip().upper()
                i.job_name = input('Nhap ten moi cua cong viec').strip().upper()
                i.job_date = input('Nhap ngay moi cua cong viec').strip()
                i.job_status = input('Nhap trang thai moi cua cong viec').strip()
                print('cap nhat tien trinh thanh cong')
        return None
def main():
    choice = ''
    ds = Job_Queue()
    while choice != '5':
        print("""
--------------- QUẢN LÝ CÔNG VIỆC -----------------
1.	Thêm mới 1 tiến trình công việc (enqueu)
2.	Hiển thị tất cả tiến trình công việc 
3.	Hiển thị tiến trình công việc đầu tiên (dequeue)
4.	Cập nhật thông tin tiến trình công việc
5.	Thoát.
""")
        choice = input('Nhap lua chon cua ban:').strip()
        if choice == '1':
            code = input('Ma cong viec:').strip().upper()
            name = input('Ten cong viec:').strip().upper()
            date = input('Ngay lam cong viec:').strip()
            status = input('trang thai cong viec:').strip()
            new_job = Job(code,name,date,status)
            ds.enqueue(new_job)
        elif choice =='2':
            ds.show_processs()
        elif choice =='3':
            job = ds.take_first_process()
            print('Tiene trinh cong viec dau tien')
            print('-----------------------------')
            print('Ma cong viec:',job.job_code) 
            print('Ten cong viec:',job.job_name) 
            print('Ngay lam:',job.job_date) 
            print('Trang thai:',job.job_status) 
            print('-----------------------------')
            if job == None:
                print('Danh sach tien trinh dang rong')
        elif choice =='4':
            code_find = input('Nhap ma code can tim:').strip().upper()
            ds.update_process(code_find)
        elif choice =='5':
            break
        else:
            print('Khong hop le')
main()