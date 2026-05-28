'''
Phân Tích
Khi chạy vòng lặp for employee_number in range(1, 4) sẽ lặp lại 3 lần

employee_number = 1:
Nhập: employee_id = "1234", full_name = "ffefe", department = "AI"
Kiểm tra điều kiện rỗng/khoảng trắng: strip() loại bỏ khoảng trắng dư thừa.

Hệ Thống bỏ qua khối lệnh if lỗi, chạy xuống dưới:
In ra phiếu hồ sơ điện tử của nhân viên 1.

employee_number = 2:
Nhập: employee_id = "   ", full_name = "fwf", department = "Shipper"
Hàm strip() biến employee_id thành chuỗi rỗng "".
Kiểm tra điều kiện if not employee_id.strip() or not full_name.strip()
Hệ thống nhảy vào khối lệnh if:
In ra cảnh báo loi du lieu

employee_number = 3:
Nhập và chạy tương tự như nhân viên 1 hoặc 2 tùy thuộc vào dữ liệu nhập vào có hợp lệ hay không.

Kết luận:
Sử dụng hàm strip() để xử lý khoảng trắng thừa. Nếu sau khi strip() mà chuỗi trở thành rỗng, dùng lệnh continue để k in phiếu và chuyển lượt

Để bỏ qua các câu lệnh phía dưới khi gặp dữ liệu lỗi phải sử dụng lệnh continue trong if.

'''

for employee_number in range(1, 4):
    print("nhan vien so ", employee_number)
    
    employee_id = input("Nhap ma nhan vien: ")
    full_name = input("Nhap ho va ten: ")
    department = input("Nhap phong ban: ")

    
    if not employee_id.strip() or not full_name.strip():
        print("LOI Ma hoac Ho ten khong duoc de trong!")
        continue
        
    print("PHIEU HO SO")
    print("Ma nhan vien:", employee_id.strip())
    print("Ho va ten:", full_name.strip())
    print("Phong ban:", department.strip())
    
print("Hoan thanh")