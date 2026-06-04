parking_lot = [
    {
        "id": 1,
        "plate": "79A-12345",
        "type": 1,
        "entry_time": 7
    },
    {
        "id": 2,
        "plate": "51F-88888",
        "type": 2,
        "entry_time": 8
    },
    {
        "id": 3,
        "plate": "43H-56789",
        "type": 1,
        "entry_time": 9
    }
]

next_id = len(parking_lot) + 1

MOTORBIKE_PRICE = 5000
CAR_PRICE = 20000

ERRORS = {
    "ERR_01": "[Lỗi]: Xe với biển số này đã tồn tại trong bãi!",
    "ERR_02": "[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!",
    "ERR_03": "[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!",
    "ERR_04": "[Lỗi]: Không tìm thấy biển số [{}] trong hệ thống!",
    "ERR_05": "[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!",
    "ERR_EMPTY": "[Lỗi]: Không được để trống dữ liệu!",
    "ERR_EMPTY_PARKING": "[Thông báo: Bãi xe hiện đang trống!]",
    "ERR_TIME": "[Lỗi]: Giờ phải nằm trong khoảng 0-24!",
    "ERR_INT": "[Lỗi]: Vui lòng nhập số nguyên!",
    "ERR_PLATE": "[Lỗi]: Biển số không đúng định dạng!"
}

while True:
    # MENU CHÍNH CHƯƠNG TRÌNH
    print("\n========== SMART PARKING SYSTEM ==========")
    print("1. Check-in xe")
    print("2. Báo cáo tồn kho")
    print("3. Tìm kiếm xe")
    print("4. Check-out xe")
    print("5. Thoát")
    print("==========================================")
    # Hiển thị menu cho người dùng lựa chọn
    choice = input("Nhập lựa chọn: ").strip()

    match choice:
        # Xử lý chức năng Check-in xe
        case "1":
            while True:
                # Nhập và kiểm tra biển số xe
                plate = input("Nhập biển số xe: ").strip().upper()
                # Không cho phép để trống
                if plate == "":
                    print(ERRORS["ERR_EMPTY"])
                    continue
                # Kiểm tra định dạng biển số: 79A-12345
                if len(plate) != 9:
                    print(ERRORS["ERR_PLATE"])
                    continue

                if not plate[0].isdigit() or not plate[1].isdigit():
                    print(ERRORS["ERR_PLATE"])
                    continue

                if not plate[2].isalpha():
                    print(ERRORS["ERR_PLATE"])
                    continue

                if plate[3] != "-":
                    print(ERRORS["ERR_PLATE"])
                    continue

                is_valid = True
                # Kiểm tra các ký tự cuối có phải số không
                for i in range(4, 9):
                    if not plate[i].isdigit():
                        is_valid = False
                        break

                if not is_valid:
                    print(ERRORS["ERR_PLATE"])
                    continue

                is_exist = False
                 # Kiểm tra biển số đã tồn tại trong bãi chưa
                for vehicle in parking_lot:
                    if vehicle["plate"].upper() == plate:
                        is_exist = True
                        break

                if is_exist:
                    print(ERRORS["ERR_01"])
                    continue

                break

            while True:
                # Nhập loại xe
                vehicle_type = input("Nhập loại xe (1-Xe máy | 2-Ô tô): ").strip()
                # Không cho phép nhập rỗng
                if vehicle_type == "":
                    print(ERRORS["ERR_EMPTY"])
                    continue
                # Kiểm tra dữ liệu nhập có phải số không
                if not vehicle_type.isdigit():
                    print(ERRORS["ERR_02"])
                    continue

                vehicle_type = int(vehicle_type)
                # Chỉ chấp nhận 1 hoặc 2
                match vehicle_type:
                    case 1:
                        break
                    case 2:
                        break
                    case _:
                        print(ERRORS["ERR_02"])

            while True:
                # Nhập giờ vào bãi
                entry_time = input("Nhập giờ vào (0-24): ").strip()
                # Không cho phép nhập rỗng
                if entry_time == "":
                    print(ERRORS["ERR_EMPTY"])
                    continue
                # Kiểm tra kiểu dữ liệu số nguyên
                if not entry_time.isdigit():
                    print(ERRORS["ERR_INT"])
                    continue

                entry_time = int(entry_time)
                # Kiểm tra giờ hợp lệ từ 0-24
                if entry_time < 0 or entry_time > 24:
                    print(ERRORS["ERR_TIME"])
                    continue

                break
                # Lưu xe vào hệ thống
            parking_lot.append({
                "id": next_id,
                "plate": plate,
                "type": vehicle_type,
                "entry_time": entry_time
            })
             # Tăng ID cho xe tiếp theo
            next_id += 1
            # Thông báo thêm xe thành công
            print(f"[Thành công]: Xe {plate} đã được đăng ký vào bãi!")
        # BÁO CÁO TỒN KHO
        case "2":
            id_header = "ID"
            plate_header = "Biển số xe"
            type_header = "Loại xe"
            entrytime_header = "Giờ vào"
            # Kiểm tra bãi xe có dữ liệu không
            if len(parking_lot) == 0:
                print(ERRORS["ERR_EMPTY_PARKING"])
                continue
            # Chuẩn bị tiêu đề bảng        
            print("\n--- DANH SÁCH XE TRONG BÃI HIỆN TẠI ---")
            # In danh sách xe hiện có trong bãi
            header = f"{id_header:^5} | {plate_header:^15} | {type_header:^10} | {entrytime_header:^8}"
            header_len = len(header)

            print(header)
            print("=" * header_len)
            # Duyệt từng xe để hiển thị thông tin
            for vehicle in parking_lot:
                if vehicle["type"] == 1:
                    type_name = "Xe máy"
                else:
                    type_name = "Ô tô"
                 # In thông tin xe
                print(f"{vehicle['id']:^5} | {vehicle['plate']:^15} | {type_name:^10} | {str(vehicle['entry_time']) + 'h':^8}")

            print("=" * header_len)

        case "3":
             # Kiểm tra bãi xe có dữ liệu không
            if len(parking_lot) == 0:
                print(ERRORS["ERR_EMPTY_PARKING"])
                continue

            while True:
                  # Nhập biển số cần tìm
                search_plate = input("Nhập biển số cần tìm: ").strip().upper()
                 # Không cho phép nhập rỗng
                if search_plate == "":
                    print(ERRORS["ERR_EMPTY"])
                    continue

                break
            # Đánh dấu trạng thái tìm kiếm
            found = False
             # Tìm kiếm tuyến tính trong danh sách xe
            for vehicle in parking_lot:
                if vehicle["plate"].upper() == search_plate: # Nếu tìm thấy biển số
                    found = True
                    # Hiển thị toàn bộ thông tin xe
                    print("\n========== THÔNG TIN XE ==========")
                    print(f"ID         : {vehicle['id']}")
                    print(f"Biển số    : {vehicle['plate']}")
                    # Chuyển mã loại xe thành tên xe
                    if vehicle["type"] == 1:
                        print("Loại xe    : Xe máy")
                    else:
                        print("Loại xe    : Ô tô")

                    print(f"Giờ vào    : {vehicle['entry_time']}h")
                    print("Trạng thái : Parked")
                    print("==================================")
                    # Thoát vòng lặp sau khi tìm thấy
                    break
            # Thông báo không tìm thấy xe        
            if found == False:
                print(ERRORS["ERR_04"].format(search_plate))
        # CHECK-OUT XE
        case "4":
            # Kiểm tra bãi xe có trống không
            if len(parking_lot) == 0:
                print(ERRORS["ERR_EMPTY_PARKING"])
                continue
            # Nhập biển số cần check-out        
            plate_input = input("Nhập biển số xe cần ra: ").strip().upper()
            # Không cho phép nhập rỗng
            if plate_input == "":
                print(ERRORS["ERR_EMPTY"])
                continue

            found_index = -1
            # Tìm vị trí xe trong danh sách
            for i in range(len(parking_lot)):
                if parking_lot[i]["plate"].upper() == plate_input:# Nếu tìm thấy biển số
                    found_index = i
                    break
             # Không tìm thấy xe trong hệ thống       
            if found_index == -1:
                print(ERRORS["ERR_04"].format(plate_input))
                continue
             # Lấy thông tin xe để xử lý thanh toán        
            entry_time = parking_lot[found_index]["entry_time"]
            vehicle_type = parking_lot[found_index]["type"]

            print(f"Tìm thấy xe: {plate_input}")
             # Hiển thị thông tin xe chuẩn bị check-out
            if vehicle_type == 1:
                print("Loại xe: Xe máy")
            else:
                print("Loại xe: Ô tô")

            print(f"Giờ vào: {entry_time}h")

            while True:
                 # Nhập giờ ra
                exit_input = input("Nhập giờ ra (0-24): ").strip()
                 # Không cho phép nhập rỗng
                if exit_input == "":
                    print(ERRORS["ERR_EMPTY"])
                    continue
                # Kiểm tra dữ liệu kiểu số        
                if not exit_input.isdigit():
                    print(ERRORS["ERR_INT"])
                    continue

                exit_time = int(exit_input)
                # Kiểm tra giờ hợp lệ
                if exit_time < 0 or exit_time > 24:
                    print(ERRORS["ERR_TIME"])
                    continue
                # Giờ ra phải lớn hơn hoặc bằng giờ vào        
                if exit_time < entry_time:
                    print(ERRORS["ERR_03"])
                    print(f"Giờ vào của xe là: {entry_time}h")
                    continue

                break
            # Tính số giờ gửi xe        
            hours_parked = exit_time - entry_time
            # Nếu gửi dưới 1 giờ thì tính tối thiểu 1 giờ
             # Tính phí theo loại xe
            if hours_parked == 0:
                hours_parked = 1
                print("(Xe gửi dưới 1 giờ, tính phí tối thiểu 1 giờ)")

            if vehicle_type == 1:
                total_fee = hours_parked * MOTORBIKE_PRICE
                type_name = "Xe máy"
                price = MOTORBIKE_PRICE
            else:
                total_fee = hours_parked * CAR_PRICE
                type_name = "Ô tô"
                price = CAR_PRICE
             # In hóa đơn thanh toán
            print("\n---------- HÓA ĐƠN ----------")
            print(f"Biển số    : {plate_input}")
            print(f"Loại xe    : {type_name}")
            print(f"Giờ vào    : {entry_time}h")
            print(f"Giờ ra     : {exit_time}h")
            print(f"Số giờ gửi : {hours_parked} giờ")
            print(f"Đơn giá    : {price} đ/giờ")
            print(f"Tổng tiền  : {total_fee} đ")
            print("------------------------------")
            # Xóa xe khỏi bãi sau khi thanh toán
            parking_lot.pop(found_index)
            # Thông báo check-out thành công
            print(f"[Thành công]: Xe {plate_input} đã ra khỏi bãi!")

        case "5":
            print("Đã thoát chương trình.")
            break

        case _:
            print(ERRORS["ERR_05"])