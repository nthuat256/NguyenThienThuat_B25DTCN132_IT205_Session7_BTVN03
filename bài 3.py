
# Input
# raw_data: chuỗi chứa thông tin nhân viên
# Lựa chọn menu
# Mã nhân viên cần tìm

# Output
# Dữ liệu gốc
# Danh sách nhân viên đã chuẩn hóa
# Kết quả tìm kiếm

# Giải pháp
# Dùng .split("|") tách từng nhân viên.
# Dùng .split(";") tách thông tin.
# Dùng:
# .strip() xóa khoảng trắng
# .upper() viết hoa ID, phòng ban
# .title() chuẩn hóa họ tên
# .replace("-", "") xóa dấu -
# Dùng .isdigit() kiểm tra số điện thoại hợp lệ.
# Dùng while True tạo menu.

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu")
    print("3. Tìm nhân viên theo ID")
    print("4. Thoát")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        print(raw_data)

    elif choice == "2":
        employees = raw_data.split("|")

        print(f"\n{'ID':<10}{'HỌ TÊN':<20}{'SĐT':<20}{'PHÒNG'}")

        for emp in employees:
            parts = emp.split(";")

            emp_id = parts[0].strip().upper()
            name = parts[1].strip().title()

            phone = parts[2].strip().replace("-", "")

            if phone.isdigit():
                phone = "******" + phone[-4:]
            else:
                phone = "Invalid Format"

            department = parts[3].strip().upper()

            print(f"{emp_id:<10}{name:<20}{phone:<20}{department}")

    elif choice == "3":
        search_id = input("Nhập mã nhân viên: ").strip().upper()

        employees = raw_data.split("|")
        found = False

        for emp in employees:
            parts = emp.split(";")

            emp_id = parts[0].strip().upper()

            if emp_id == search_id:
                print("Tìm thấy nhân viên")
                print("Họ tên:", parts[1].strip().title())
                found = True
                break

        if not found:
            print("Không tìm thấy nhân viên")

    elif choice == "4":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ!")
