# Phân tích lỗi:
# - Hệ thống yêu cầu số lượng nhân sự phải lớn hơn 0.
# - Nếu người dùng nhập số âm hoặc số 0 thì dữ liệu không hợp lệ.
# - Chương trình cần dùng vòng lặp while để bắt nhập lại cho đến khi đúng.
# - Khi nhập đúng số dương, hệ thống mới xác nhận thành công và kết thúc.

print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")

# Khởi tạo giá trị ban đầu
employee_count = 0

# Vòng lặp kiểm tra dữ liệu hợp lệ
while employee_count <= 0:

    # Nhập số lượng nhân sự mới
    employee_count = int(
        input("Vui lòng nhập số lượng nhân sự mới trong tháng này: ")
    )

    # Kiểm tra dữ liệu không hợp lệ
    if employee_count <= 0:
        print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.\n")

# Khi dữ liệu hợp lệ
print(
    f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {employee_count} nhân sự mới!"
)

print("--- CHƯƠNG TRÌNH KẾT THÚC ---")