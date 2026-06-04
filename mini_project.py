parking_lot = []
next_id = 1

while True:
    print("\n===== QUẢN LÝ BÃI XE =====")
    print("1. Check-in")
    print("2. Check-out")
    print("3. Hiển thị xe đang đỗ")
    print("4. Tìm kiếm xe")
    print("5. Thoát")

    choice = input("Chọn chức năng: ")

    match choice:
        case "1":
            plate = input("Nhập biển số: ").strip()
            if plate == "":
                print("[Lỗi]: Biển số không được để trống!")
                continue
            found = False
            for vehicle in parking_lot:
                if vehicle["plate"] == plate:
                    found = True
                    break
            if found:
                print("[Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
                continue
            while True:
                vehicle_type = input("Nhập loại xe (1: Xe máy, 2: Ô tô): ")
                if vehicle_type == "1" or vehicle_type == "2":
                    break
                print("[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
            entry_time = input("Nhập giờ vào: ")
            if not entry_time.isdigit():
                print("[Lỗi]: Giờ vào không hợp lệ!")
                continue
            entry_time = int(entry_time)
            parking_lot.append({
                "id": next_id,
                "plate": plate,
                "type": int(vehicle_type),
                "entry_time": entry_time
            })
            next_id += 1
            print(f"[Thành công]: Xe {plate} đã được đăng ký vào bãi")

        case "2":
            if len(parking_lot) == 0:
                print("[Danh sách trống]")
                continue
            plate = input("Nhập biển số: ")
            vehicle_found = None
            for vehicle in parking_lot:
                if vehicle["plate"] == plate:
                    vehicle_found = vehicle
                    break
            if vehicle_found is None:
                print(f"[Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")
                continue
            while True:
                exit_time = input("Nhập giờ ra: ")
                if not exit_time.isdigit():
                    print("[Lỗi]: Giờ ra không hợp lệ!")
                    continue
                exit_time = int(exit_time)
                if exit_time < vehicle_found["entry_time"]:
                    print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                    continue
                break
            duration = exit_time - vehicle_found["entry_time"]
            if vehicle_found["type"] == 1:
                fee = duration * 5000
            else:
                fee = duration * 10000
            parking_lot.remove(vehicle_found)
            print(f"[Thành công]: Xe {plate} đã ra bãi")
            print("Thời gian gửi:", duration, "giờ")
            print("Phí gửi xe:", fee, "VNĐ")

        case "3":
            if len(parking_lot) == 0:
                print("[Danh sách trống]")
                continue
            print(f"{'Biển số':<15}{'Loại xe':<15}{'Giờ vào':<10}")
            for vehicle in parking_lot:
                vehicle_type = "Xe máy" if vehicle["type"] == 1 else "Ô tô"
                print(
                    f"{vehicle['plate']:<15}"
                    f"{vehicle_type:<15}"
                    f"{vehicle['entry_time']:<10}"
                )

        case "4":
            plate = input("Nhập biển số cần tìm: ")
            vehicle_found = None
            for vehicle in parking_lot:
                if vehicle["plate"] == plate:
                    vehicle_found = vehicle
                    break
            if vehicle_found is None:
                print(f"[Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")
                continue
            vehicle_type = "Xe máy" if vehicle_found["type"] == 1 else "Ô tô"
            print("Biển số:", vehicle_found["plate"])
            print("Loại xe:", vehicle_type)
            print("Giờ vào:", vehicle_found["entry_time"])

        case "5":
            print("Thoát chương trình.")
            break

        case _:
            print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")