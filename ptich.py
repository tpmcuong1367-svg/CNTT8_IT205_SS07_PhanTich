raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "


def normalize_phone(phone):
    phone = phone.strip().replace("-", "")

    if phone.isdigit():
        return "******" + phone[-4:]

    return "Invalid Format"


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if choice not in ["1", "2", "3", "4"]:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if choice == "1":
        print("\nDỮ LIỆU GỐC:")
        print(raw_data)

    elif choice == "2":
        employee_list = raw_data.split("|")

        print("\n{:<10} {:<20} {:<15} {:<10}".format(
            "ID",
            "HỌ TÊN",
            "ĐIỆN THOẠI",
            "PHÒNG BAN"
        ))

        print("-" * 60)

        for employee in employee_list:
            info = employee.split(";")

            employee_id = info[0].strip().upper()
            employee_name = info[1].strip().title()
            phone = normalize_phone(info[2])
            department = info[3].strip().upper()

            print(
                f"{employee_id:<10} "
                f"{employee_name:<20} "
                f"{phone:<15} "
                f"{department:<10}"
            )

    elif choice == "3":
        search_id = input("Nhập mã nhân viên: ").strip().upper()

        employee_list = raw_data.split("|")

        found = False

        for employee in employee_list:
            info = employee.split(";")

            employee_id = info[0].strip().upper()

            if employee_id == search_id:
                employee_name = info[1].strip().title()
                phone = normalize_phone(info[2])
                department = info[3].strip().upper()

                print("\nTHÔNG TIN NHÂN VIÊN")
                print("ID:", employee_id)
                print("Họ tên:", employee_name)
                print("Điện thoại:", phone)
                print("Phòng ban:", department)

                found = True
                break

        if not found:
            print("Không tìm thấy nhân viên")

    else:
        print("Thoát chương trình")
        break