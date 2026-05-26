# Khởi tạo giá trị ban đầu không hợp lệ
employee_count = 0

# Lặp cho đến khi nhập số dương
while employee_count <= 0:

    # Nhập số lượng nhân sự
    employee_count = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))

    # Kiểm tra dữ liệu không hợp lệ
    if employee_count <= 0:
        print("\n[ERROR] Số lượng nhân sự phải lớn hơn 0!\n")

# Nếu hợp lệ
print(f"\n[Thành công] Đã ghi nhận yêu cầu cấp phát tài sản cho {employee_count} nhân sự mới")