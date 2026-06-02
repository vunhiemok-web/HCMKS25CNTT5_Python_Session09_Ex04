order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED",
    "GE003 - CANCELLED",
    "GE003 - CANCELLED",
    "GE002 - DELIVERING",
    "GE002 - DELIVERING"
]


def main():
    while True:
        print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
        print("1. Hiển thị danh sách đơn hàng")
        print("2. Cập nhật danh sách đơn hàng")
        print("3. Thống kê đơn hàng theo trạng thái")
        print("4. Thoát chương trình")

        choice = int(input(">> Nhập lựa chọn: "))
        match choice:
            case 1:
                if order_list == []:
                    print(" Danh sách đơn hàng hiện đang trống")
                else:
                    print("Danh sách đơn hàng hiện tại:")
                    for index, order in enumerate(order_list):
                        print(f"{index}: {order}")
            
            case 2:
                while True:
                    print("----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
                    print("1. Thêm đơn hàng mới")
                    print("2. Sửa đơn hàng theo vị trí")
                    print("3. Xóa đơn hàng theo vị trí")
                    print("4. Quay lại menu chính")
                    
                    choice_order = int(input(">> Nhập lựa chọn: "))
                    match choice_order:
                        case 1:
                            id_order = input("Nhập mã đơn hàng mới: ")
                            status_order = input("Nhập trạng thái đơn mới: ")
                            
                            id_order = id_order.strip().upper()
                            status_order = status_order.strip().upper()
                            
                            new_order = f"{id_order} - {status_order}"
                            order_list.append(new_order)
                        case 2:
                            index_order = input("Nhập vị trí đơn hàng cần sửa: ")
                            index_order -= 1
                            flag = True
                            for index in range(len(order_list)):
                                if index_order == index:
                                    flag = False
                                    new_id_order = input("Nhập mã cập nhật mới: ")
                                    new_status_order = input("Nhập trạng thái cập nhật mới: ")
                                    
                                    new_id_order = new_id_order.strip().upper()
                                    new_status_order = new_status_order.strip().upper()
                                    order_list[index_order] = f"{new_id_order} - {new_status_order}"
                                    print(order_list)
                                    break
                                
                            if flag:
                                print("Không tồn tại đơn hàng ở vị trí này")
                        case 3:
                            index_order_delete = input("Nhập vị trí đơn hàng cần xóa: ")
                            index_order_delete -= 1
                            flag = True
                            for index in range(len(order_list)):
                                if index_order_delete == index:
                                    flag = False
                                    order_lastest_delete = order_list.pop(index_order_delete)
                                    print(f"Đã xóa đơn hàng: {order_lastest_delete}")
                                
                        case 4:
                            print("Thoát cập nhật!")
                            break
                        case _:
                            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
            case 3:
                total = 0
                count_pending = 0
                count_delivering = 0
                count_cancelled = 0
                for order in order_list:
                    idproduct_status = order.split("-")
                    status = idproduct_status[1].strip()
                    
                    if status == "PENDING":
                        count_pending += 1
                    elif status == "DELIVERING":
                        count_delivering += 1
                    elif status == "CANCELLED":
                        count_cancelled += 1
                    total += 1
                
                print("===== THỐNG KÊ ĐƠN HÀNG =====")
                print(f"Số đơn hàng trạng thái PENDING: {count_pending}")
                print(f"Số đơn hàng trạng thái delivering: {count_delivering}")
                print(f"Số đơn hàng trạng thái cancelled: {count_cancelled}")
                print(f"Tổng số đơn là: {total}")
            
            case 4:
                print(" Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
if __name__ == "__main__":
    main()