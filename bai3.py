order_list = ["GE001", "GE002", "GE003"]
menu = '''
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình
'''
while True:
    print(menu)
    choice = input("Nhập lựa chọn của bạn: ")
    if choice.isdigit():
        choice = int(choice)
    else:
        print("Lựa chọn không hợp lệ")
        continue
    
    match choice:
        case 1:
            if order_list == []:
                print(" Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for index, values in enumerate(order_list, start=1):
                    print(f"{index}. {values}")
        
        case 2:
            id_input = input("Nhập mã đơn hàng mới: ").strip().upper()
            order_list.append(id_input)
            print("Danh sách đơn hàng hiện tại:")
            print(order_list)
            
        case 3: 
            input_delete = input("Nhập mã đơn hàng muốn xóa: ").strip().upper()
            is_existed = False
            for id in order_list:
                if id == input_delete:
                    is_existed = True
                    break
            if is_existed:
                order_list.remove(input_delete)
            else:
                print("Không tìm thấy mã đơn hàng cần xóa.")
                
        case 4:
            print("Thoát chương trình!!!")
            break
        case _: 
            print("Không hợp lệ")


'''
- input: 
    +lựa chọn menu
    +mã đơn hàng mới
    + Mã đơn hàng cần xóa
    
- OUTPUT:
    thông báo 
    
- các phương thức cần: remove, strip, upper , append, isdigit
- Pseudocode 
- khởi tạo list
- bắt đầu vòng ljapw
- in menu
- cho người dùng nhập 
- 1: hiện ra thông tin
- 2: lấy mã từ người dùng rồi chuẩn hóa cuối cùng thêm vào list
- 3: lấy mã từ người dùng rồi chuẩn hóa, tìm có trong list k, nếu có thì xóa k thì báo lỗi
- 4: thoát
- 5 : check dèault
'''
