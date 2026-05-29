# 1. Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# 2. Lấy mã nhân viên (Thay index 0 bằng key chính xác)
employee_id = employee["employee_id"]

# 3. Lấy họ tên nhân viên (Sửa key "name" thành "full_name")
full_name = employee["full_name"]

# 4. Cập nhật trạng thái nhân viên (Sửa key "employee_status" thành "status")
employee["status"] = "official"

# 5. Thêm lương cơ bản (Bỏ .append(), dùng cú pháp tạo key mới trực tiếp)
employee["base_salary"] = 15000000

# 6. Xóa thông tin phòng ban (Sửa key "team" thành "department")
del employee["department"]

# 7. Hiển thị kết quả ra Console
print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)