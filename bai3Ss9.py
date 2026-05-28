order_list = ["GE001", "GE002", "GE003"]

while True:
    # 1. In Menu giao diện
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    
    # Nhận lựa chọn và xóa khoảng trắng thừa
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    # 2. Xử lý logic bằng match-case
    match choice:
        case '1':
            # Chức năng 1: Hiển thị danh sách
            if not order_list:  # Cách kiểm tra list rỗng chuẩn nhất trong Python
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                # Sử dụng enumerate để tự động sinh số thứ tự
                for index, order in enumerate(order_list, 1):
                    print(f"{index}. {order}")
                    
        case '2':
            # Chức năng 2: Thêm đơn hàng
            # Bẫy 1: Dùng .strip() xóa khoảng trắng, .upper() viết hoa toàn bộ
            new_order = input("Nhập mã đơn hàng mới: ").strip().upper()
            
            if new_order == "":
                print("Lỗi: Mã đơn hàng không được để trống!")
            else:
                order_list.append(new_order)
                print(f"Đã thêm đơn hàng '{new_order}' thành công!")
                
        case '3':
            # Chức năng 3: Xóa đơn hàng
            del_order = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
            
            # Bẫy 2: Kiểm tra tồn tại trước khi xóa để tránh ValueError
            if del_order in order_list:
                order_list.remove(del_order)
                print(f"Đã xóa đơn hàng '{del_order}' thành công!")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa!")
                
        case '4':
            # Chức năng 4: Thoát chương trình
            print("Thoát chương trình. Hẹn gặp lại!")
            break
            
        case _:
            # Bẫy 3: Xử lý ngoại lệ khi nhập sai lựa chọn
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")